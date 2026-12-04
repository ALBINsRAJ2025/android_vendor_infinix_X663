<p align="center">
  <img src="https://raw.githubusercontent.com/ALBINsRAJ2025/android_vendor_infinix_X663/lineage-19.1/assets/banner.png" width="100%" alt="LineageOS Banner"/>
</p>

# 📦 Vendor Blobs for Infinix Note 11 (X663)

**Source-built vendor repository for the Infinix Note 11 — MediaTek MT6768 / Helio G88 (MT6769H), Android 12.**

<p align="center">
  <img src="assets/infinix-note-11-x663-github.png" alt="Infinix Note 11 X663" width="800" style="border-radius: 14px; box-shadow: 0 18px 40px rgba(0,0,0,0.45);" />
</p>

---

## Device Specifications

| | |
| --- | --- |
| **Model** | Infinix Note 11 (X663) |
| **SoC** | MediaTek MT6768 / Helio G88 (MT6769H) (2× Cortex-A75 + 6× Cortex-A55) |
| **Display** | 6.7" 1080×2400, 393 dpi, 60 Hz |
| **Stock ROM** | XOS 10.6.0, Android 12, `X663-H6915ABCEFGHIO-S-GL-230918V670` |
| **Partitions** | Virtual A/B, dynamic (`system`, `system_ext`, `product`, `vendor`) |
| **First API level** | 30 |
| **Vendor VNDK** | 31 |

## 🚦 Current State / Status

- **Compilation**: **Build completed successfully** (`lineage-19.1` compiles cleanly to flashable zip via `mka bacon`).
- **Boot Status**: **Stuck at splash screen** (device reaches the initial Infinix boot splash logo, currently under active bring-up / early init debugging).

## SELinux policy inputs

The extracted files under `proprietary/etc/selinux/` are retained as stock
references for the device tree's CIL converter and regression tests. The
vendor makefile excludes that entire directory from image copies, including
the stock `vendor_sepolicy.cil` and precompiled policy. The device tree's
`BOARD_VENDOR_SEPOLICY_DIRS` sources own the source-compiled vendor policy and
its contexts; `device.mk` disables use of a precompiled policy. The independent
stock ODM policy is handled by the device tree.

## 🔨 Build

Build with the official LineageOS guide, cloning the device and vendor repositories into the source tree:

```bash
mkdir -p ~/android/lineage
cd ~/android/lineage

repo init -u https://github.com/LineageOS/android.git -b lineage-19.1 --git-lfs
repo sync -c -j$(nproc --all) --force-sync --no-clone-bundle --no-tags

git clone https://github.com/ALBINsRAJ2025/android_device_infinix_X663 \
    -b lineage-19.1 device/infinix/X663
git clone https://github.com/ALBINsRAJ2025/android_vendor_infinix_X663 \
    -b lineage-19.1 vendor/infinix/X663

source build/envsetup.sh
lunch lineage_X663-userdebug
mka bacon -j$(nproc --all)
```

## ⚖️ Licensing

Original makefiles, scripts, and documentation are licensed under **Apache-2.0** (see `LICENSE` and `NOTICE`).
