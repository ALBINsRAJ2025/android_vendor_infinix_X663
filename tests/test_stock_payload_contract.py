#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
import unittest
from pathlib import Path


VENDOR = Path(__file__).resolve().parents[1]
PAYLOAD = VENDOR / "proprietary"


class StockPayloadContractTest(unittest.TestCase):
    def test_stock_build_identity(self):
        text = (VENDOR / "README.md").read_text()
        self.assertIn("X663-H6915ABCEFGHIO-S-GL-230918V670", text)
        board = (VENDOR / "BoardConfigVendor.mk").read_text()
        self.assertIn("DEVICE_FRAMEWORK_COMPATIBILITY_MATRIX_FILE", board)

    def test_critical_stock_payload_exists(self):
        required = (
            "etc/selinux/vendor_sepolicy.cil",
            "etc/selinux/plat_pub_versioned.cil",
            "bin/hw/android.hardware.boot@1.2-service",
            "bin/hw/android.hardware.keymaster@4.1-service.trustonic",
            "bin/hw/android.hardware.media.c2@1.2-mediatek",
            "bin/hw/android.hardware.usb@1.2-service-mediatekv2",
            "lib/egl/libGLES_mali.so",
            "lib64/egl/libGLES_mali.so",
        )
        for relative in required:
            path = PAYLOAD / relative
            self.assertTrue(path.is_file() or path.is_symlink(), "missing stock payload: %s" % relative)

    def test_payload_list_does_not_drop_critical_files(self):
        listing = (VENDOR / "proprietary-files.txt").read_text()
        required = (
            "vendor/etc/selinux/vendor_sepolicy.cil",
            "vendor/bin/hw/android.hardware.boot@1.2-service",
            "vendor/bin/hw/android.hardware.keymaster@4.1-service.trustonic",
            "vendor/bin/hw/android.hardware.media.c2@1.2-mediatek",
            "vendor/bin/hw/android.hardware.usb@1.2-service-mediatekv2",
            "vendor/lib/egl/libGLES_mali.so",
            "vendor/lib64/egl/libGLES_mali.so",
        )
        for relative in required:
            self.assertIn(relative, listing)

    def test_stock_selinux_payload_is_not_copied_into_vendor_image(self):
        makefile = (VENDOR / "X663-vendor.mk").read_text()
        self.assertIn(
            "vendor/infinix/X663/proprietary/etc/selinux/%",
            makefile,
            "the complete extracted SELinux payload must remain a conversion "
            "reference, not a product copy",
        )


if __name__ == "__main__":
    unittest.main()
