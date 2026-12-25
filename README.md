# ASUS Zenbook A16 — RPM Packages

RPM spec files for the ASUS Zenbook A16 Linux bring-up, targeting Fedora on Qualcomm Snapdragon X2 Elite (Glymur).

## Packages

| Package | Description |
|---|---|
| `zenbook-a16-linux` | Linux kernel and hardware enablement for the Zenbook A16. |
| `qcom-va-driver` | VA-API hardware video decoding and encoding through Qualcomm Iris, including Vulkan video processing. |
| `util-linux` | Util-linux patched to report CPU model correctly |

## Building

The spec files are intended for Fedora COPR builds on `aarch64`.

## Instalation

```
sudo dnf copr enable rafi67000/zenbook 
sudo dnf install zenbook-a16-kernel qcom-va-driver
```

## Upstream projects

- [zenbook-a16-linux](https://github.com/FixItFoundry/zenbook-a16-linux)
- [qcom-va-driver](https://github.com/radxa-pkg/qcom-va-driver)

## Disclaimer

This is an unofficial packaging repository. Hardware support is experimental and may change as upstream Linux support evolves.

All credit goes to the respective upstream developers and contributors.