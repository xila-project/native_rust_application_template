from pathlib import Path
import tempfile
import unittest
from unittest import mock

import check


class Messages(unittest.TestCase):
    def test_a_missing_target_prints_the_usage(self):
        with mock.patch("sys.argv", ["check.py"]), self.assertRaises(SystemExit) as error:
            check.main()
        self.assertIn("Usage: check.py <target>", error.exception.code)

    def test_the_toolchain_is_read_from_the_workspace_root(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "mise.toml").write_text('[vars]\nnightly_version = "nightly-1"\n')
            (root / "rust-toolchain.toml").write_text('[toolchain]\nchannel = "nightly-1"\n')
            check.check_toolchain(root, root)
            (root / "mise.toml").write_text("[vars]\n")
            with self.assertRaises(SystemExit) as error:
                check.check_toolchain(root, root)
        self.assertIn("nightly_version", error.exception.code)


if __name__ == "__main__":
    unittest.main()
