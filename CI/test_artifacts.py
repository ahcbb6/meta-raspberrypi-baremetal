# SPDX-License-Identifier: MIT

from pathlib import Path
import subprocess
import tempfile
import unittest

import artifacts


class ArtifactsTest(unittest.TestCase):
    def test_both_example_sets_exclude_symlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            deploy = root / "tmp/deploy/images/raspberrypi-pico"
            deploy.mkdir(parents=True)
            names = {"blink.elf", "blink.uf2", "FreeRTOS-example.elf", "FreeRTOS-example.uf2"}
            for name in names:
                (deploy / name).write_text(name)
            (deploy / "link.elf").symlink_to("blink.elf")
            (deploy / "ignored.bin").write_text("ignored")
            artifacts.images(root, root / "images", "raspberrypi-pico")
            self.assertEqual({path.name for path in (root / "images").iterdir()}, names)

    def test_missing_uf2_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            deploy = root / "tmp/deploy/images/raspberrypi-pico"
            deploy.mkdir(parents=True)
            (deploy / "blink.elf").write_text("elf")
            with self.assertRaises(RuntimeError):
                artifacts.images(root, root / "images", "raspberrypi-pico")

    def test_sstate_snapshot_survives_removal_of_mirror(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            sstate, mirror = root / "sstate", root / "mirror"
            sstate.mkdir()
            mirror.mkdir()
            (mirror / "fetched").write_bytes(b"cached task")
            (sstate / "fetched").symlink_to(mirror / "fetched")
            artifacts.materialize_sstate(sstate, mirror)
            (mirror / "fetched").unlink()
            mirror.rmdir()
            archive = root / "sstate.tar.zst"
            artifacts.archive(sstate, archive)
            restored = root / "restored"
            restored.mkdir()
            subprocess.run(["tar", "--zstd", "-xf", str(archive), "-C", str(restored)], check=True)
            self.assertFalse((restored / "fetched").is_symlink())
            self.assertEqual((restored / "fetched").read_bytes(), b"cached task")


if __name__ == "__main__":
    unittest.main()
