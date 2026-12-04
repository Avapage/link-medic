import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from linkmedic.core import scan_tree, is_local


class LinkTest(unittest.TestCase):
    def test_remote_links_are_not_local(self):
        self.assertFalse(is_local("https://example.com/x.md"))
        self.assertFalse(is_local("#anchor"))
        self.assertTrue(is_local("docs/guide.md"))

    def test_broken_link_found_good_link_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "real.md"), "w") as fh:
                fh.write("# real\n")
            with open(os.path.join(tmp, "index.md"), "w") as fh:
                fh.write("[ok](real.md)\n[gone](missing.md)\n[web](https://example.com)\n")
            files, broken = scan_tree(tmp)
            self.assertEqual(len(files), 2)
            self.assertEqual(len(broken), 1)
            self.assertEqual(broken[0].target, "missing.md")
            self.assertEqual(broken[0].line, 2)

    def test_subdirectory_link_resolves(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "docs"))
            with open(os.path.join(tmp, "docs", "a.md"), "w") as fh:
                fh.write("[up](../top.md)\n")
            with open(os.path.join(tmp, "top.md"), "w") as fh:
                fh.write("# t\n")
            _, broken = scan_tree(tmp)
            self.assertEqual(broken, [])


if __name__ == "__main__":
    unittest.main()
