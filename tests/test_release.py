"""Offline release workflow tests. Run with python3 -m unittest discover -s tests."""
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import publish


def vote(state="APPROVED", commit="latest", login="reviewer", kind="User"):
    return {"state": state, "commit_id": commit, "user": {"login": login, "type": kind}}


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.pr = {
            "head": {"sha": "latest", "ref": "preview", "repo": {"full_name": publish.REPO}},
            "base": {"sha": "base", "ref": "main"}, "number": 1, "state": "open",
            "user": {"login": "author"}, "draft": False, "html_url": "mock-pr",
            "title": "Release updates", "mergeable": True, "mergeable_state": "clean",
        }
        self.existing = [self.pr]
        self.reviews = [vote()]
        self.permission = "write"
        self.merge = Mock(return_value={"merged": True, "sha": "merged"})
        self.create = Mock(return_value=self.pr)

    def api(self, path, data=None, method=None):
        if path.startswith("pulls?"):
            return self.existing
        if path == "pulls":
            return self.create(data)
        if path == "pulls/1":
            return self.pr
        if path.startswith("pulls/1/reviews?"):
            start = (int(path.split("=")[-1]) - 1) * 100
            return self.reviews[start:start + 100]
        if path.startswith("collaborators/"):
            return {"permission": self.permission}
        if path.startswith("commits/latest/check-runs"):
            return {"check_runs": [{"name": "check", "conclusion": "success", "status": "completed"}]}
        if path == "pulls/1/merge" and method == "PUT":
            return self.merge(data)
        self.fail(path)

    def release(self, *answers):
        with patch.object(publish, "git", side_effect=["", "index.html", "base", "", "diff", "log"]), \
                patch("builtins.input", side_effect=answers), patch("builtins.print"):
            return publish.production(self.api, "base", "latest")

    def test_first_run_only_opens_release_pr(self):
        self.existing = []
        self.assertIsNone(self.release("", "y"))
        self.assertEqual(self.create.call_args.args[0]["base"], "main")
        self.assertEqual(self.create.call_args.args[0]["head"], "preview")
        self.merge.assert_not_called()

    def test_requires_valid_current_review(self):
        for votes in ([], [vote("COMMENTED")], [vote(commit="old")], [vote(kind="Bot")],
                      [vote(login="author")], [vote(), vote("DISMISSED")],
                      [vote(), vote("CHANGES_REQUESTED", login="other")],
                      [vote()] * 100 + [vote("CHANGES_REQUESTED")]):
            with self.subTest(votes=votes), self.assertRaises(SystemExit):
                self.reviews = votes
                self.release()
        self.reviews = [vote()]
        self.permission = "read"
        with self.assertRaises(SystemExit):
            self.release()
        self.merge.assert_not_called()

    def test_approval_rechecked_after_confirmation(self):
        def revoke(prompt):
            self.reviews = []
            return "y"
        with patch.object(publish, "confirm", side_effect=revoke), self.assertRaises(SystemExit):
            self.release("")
        self.merge.assert_not_called()

    def test_approved_pr_merges_only_reviewed_head(self):
        self.reviews = [vote("CHANGES_REQUESTED"), vote(), vote("COMMENTED")]
        self.assertEqual(self.release("", "y"), "merged")
        self.create.assert_not_called()
        self.assertEqual(self.merge.call_args.args[0]["sha"], "latest")

    def test_preview_does_not_require_release_approval(self):
        self.pr["base"]["ref"] = "preview"
        self.reviews = []
        publish.check_reviews(self.api, "pulls/1", self.pr)
