%global revision 23
%global rpm_revision 1
%global branch main
%global kver 7.3.11
%global build_date 20261231
%global base_commit 5e357b17c0c27529e0b1b9f1cf9abac3050b4d6f

# Keep the release expected by FixItFoundry's builder and boot verifier.
%global krel %{kver}-a16pkg%{revision}+%{rpm_revision}
%global legacy_kname kernel-zenbook-a16-%{krel}
%global bundle_version %{build_date}.%{revision}

%global support_name zenbook-a16-support
%global kernel_dir /usr/lib/modules/%{krel}
%global devel_dir /usr/src/kernels/%{krel}

%global __os_install_post %{nil}
%global _build_id_links none
%global debug_package %{nil}

%global kernel_name kernel-zenbook-a16

Name:           zenbook-a16-kernel
Version:        %{kver}
Release:        %{revision}.%{rpm_revision}%{?dist}
Summary:        Linux kernel for ASUS Zenbook A16
License:        GPL-2.0-only
URL:            https://github.com/FixItFoundry/zenbook-a16-linux
Source0:        %{url}/archive/refs/heads/%{branch}.tar.gz

ExclusiveArch:  aarch64
AutoReqProv:    no

BuildRequires:  git
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  clang
BuildRequires:  llvm
BuildRequires:  lld
BuildRequires:  bc
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  openssl
BuildRequires:  openssl-devel
BuildRequires:  elfutils-libelf-devel
BuildRequires:  dwarves
BuildRequires:  python3
BuildRequires:  dtc
BuildRequires:  kmod
BuildRequires:  perl
BuildRequires:  rsync
BuildRequires:  cpio
BuildRequires:  xz
BuildRequires:  zstd
BuildRequires:  gzip
BuildRequires:  tar
BuildRequires:  diffutils
BuildRequires:  findutils

%description
Source package for the ASUS Zenbook A16 kernel.

%package -n %{kernel_name}
Summary:        Linux kernel for ASUS Zenbook A16
AutoReqProv:    no

# This package tracks the latest managed release and owns a single global
# kernel-release marker. Its payload subpackages, not this tracker, are
# install-only. Older core/modules/devel packages can coexist.
Requires:       %{kernel_name}-core%{?_isa} = %{version}-%{release}
Requires:       %{kernel_name}-modules%{?_isa} = %{version}-%{release}
Obsoletes:      zenbook-a16-kernel <= %{bundle_version}-%{release}

%description -n %{kernel_name}
Tracking package for the ASUS Zenbook A16 Linux kernel. Installs the
matching kernel image and modules. Previous kernel payloads are retained
for rollback, subject to the package manager's install-only policy.

%package -n %{kernel_name}-core
Summary:        Core Linux kernel for ASUS Zenbook A16
AutoReqProv:    no

# Match the kernel's own release, not just its upstream version.
Provides:       kernel = %{version}-%{release}
Provides:       kernel-uname-r(%{krel})
Provides:       kernel-core-uname-r(%{krel})
Provides:       %{kernel_name}-core-uname-r(%{krel})
Provides:       installonlypkg(kernel)
Provides:       zenbook-a16-dsp-abi = 1

Requires:       %{kernel_name}-modules%{?_isa} = %{version}-%{release}
Requires:       %{support_name} >= %{bundle_version}-%{release}
Requires(pre):  %{support_name} >= %{bundle_version}-%{release}
Requires(preun): %{support_name} >= %{bundle_version}-%{release}
Requires(postun): %{support_name} >= %{bundle_version}-%{release}
Requires(preun): rpm
Requires(postun): rpm
Recommends:     linux-firmware

# The old monolithic package owns the same runtime paths. Do not allow
# it and this split version of the same kernel release to coexist.
Conflicts:      %{legacy_kname}

%description -n %{kernel_name}-core
Linux kernel image, configuration, device trees, built-in module
metadata and boot verification metadata for the ASUS Zenbook A16.

%package -n %{kernel_name}-modules
Summary:        Linux kernel modules for ASUS Zenbook A16
AutoReqProv:    no

# Combine Fedora's modules-core/modules/modules-extra roles in one RPM.
Provides:       kernel-modules = %{version}-%{release}
Provides:       kernel-modules-core = %{version}-%{release}
Provides:       kernel-modules-extra = %{version}-%{release}
Provides:       kernel-modules-uname-r(%{krel})
Provides:       kernel-modules-core-uname-r(%{krel})
Provides:       kernel-modules-extra-uname-r(%{krel})
Provides:       installonlypkg(kernel-module)

Requires:       %{kernel_name}-core%{?_isa} = %{version}-%{release}
Requires(posttrans): kmod

%description -n %{kernel_name}-modules
Loadable kernel modules, module indexes and conventional build/source
links for the matching ASUS Zenbook A16 kernel.

%package -n %{kernel_name}-tpm
Summary:        Qualcomm firmware TPM driver
AutoReqProv:    no

Provides:       %{kernel_name}-tpm-uname-r(%{krel})
Provides:       installonlypkg(kernel-module)

Requires:       %{kernel_name}-core%{?_isa} = %{version}-%{release}
Requires:       %{kernel_name}-modules%{?_isa} = %{version}-%{release}
Requires(posttrans): kmod
Requires(postun): kmod

%description -n %{kernel_name}-tpm
Qualcomm TPM 2.0 support through QSEECOM
for the ASUS Zenbook A16.

This package is optional and contains the signed in-tree
TPM driver for the matching kernel release.

%package -n %{kernel_name}-devel
Summary:        Development files for the ASUS Zenbook A16 kernel
AutoReqProv:    no

Provides:       kernel-devel = %{version}-%{release}
Provides:       kernel-devel-uname-r(%{krel})
Provides:       installonlypkg(kernel)

Requires:       findutils
Requires:       perl-interpreter
Requires:       openssl-devel
Requires:       elfutils-libelf-devel
Requires:       bison
Requires:       flex
Requires:       make
Requires:       gcc
Requires:       clang
Requires:       lld
Requires:       llvm
Requires:       python3

%description -n %{kernel_name}-devel
Prepared kernel headers, generated configuration, Module.symvers and
build tools for compiling external modules against the matching ASUS
Zenbook A16 kernel.

%package -n %{kernel_name}-devel-matched
Summary:        Matching ASUS Zenbook A16 kernel and development files
AutoReqProv:    no
Provides:       kernel-devel-matched = %{version}-%{release}

Requires:       %{kernel_name}-core%{?_isa} = %{version}-%{release}
Requires:       %{kernel_name}-devel%{?_isa} = %{version}-%{release}

%description -n %{kernel_name}-devel-matched
Meta package that installs matching kernel and external module
development packages.

%package -n %{support_name}
Version:        %{bundle_version}
Summary:        ASUS Zenbook A16 hardware and boot integration
AutoReqProv:    no

Requires:       bash
Requires:       coreutils
Requires:       python3
Requires:       kmod
Requires:       util-linux
Requires:       dtc
Requires:       dracut
Requires:       systemd
Requires:       systemd-udev
Requires:       grubby
Requires:       grub2-tools
Requires:       xz
Requires:       zstd
Requires(pre):  bash, coreutils

Recommends:     lsp-plugins-lv2
Recommends:     pipewire-module-filter-chain-lv2

%description -n %{support_name}
Hardware configuration, firmware verification, boot integration,
audio configuration and initramfs hooks for the ASUS Zenbook A16.

%prep
%setup -q -n zenbook-a16-linux-%{branch}

sha256sum --quiet -c kernel/stable/SHA256SUMS

# Adjust only the extracted source tree; no upstream fork or patch file.
python3 - <<'PYTHON'
from pathlib import Path
import re

if not re.fullmatch(r'[1-9][0-9]*', '%{rpm_revision}'):
    raise ValueError('Invalid RPM revision')

def replace_once(filename, old, new):
    p = Path(filename)
    text = p.read_text()
    if text.count(old) != 1:
        raise RuntimeError(f'Unexpected upstream source: {filename}: {old}')
    p.write_text(text.replace(old, new, 1))

builder = 'kernel/stable/build.sh'
package = 'packaging/zenbook-a16-kernel/package.py'
lifecycle = 'packaging/zenbook-a16-kernel/package-kernel.sh'

replace_once(builder,
    'local_version="-a16pkg${revision}+"',
    'local_version="-a16pkg${revision}+${RPM_REVISION:-}"')
replace_once(package, 'import json\n', 'import json\nimport os\n')
replace_once(package,
    "f'-a16pkg{revision}+'",
    "f'-a16pkg{revision}+{os.environ.get(\"RPM_REVISION\", \"\")}'")
replace_once(package,
    r"-a16pkg[1-9][0-9]*\+', release",
    r"-a16pkg[1-9][0-9]*\+(?:[1-9][0-9]*)?', release")
replace_once(lifecycle,
    r'-a16pkg[1-9][0-9]*\+$',
    r'-a16pkg[1-9][0-9]*\+([1-9][0-9]*)?$')
PYTHON

new_hash=$(sha256sum kernel/stable/build.sh | cut -d' ' -f1)

sed -i "/  kernel\/stable\/build\.sh$/s/^[0-9a-f]\{64\}/$new_hash/" \
    kernel/stable/SHA256SUMS

sha256sum --quiet -c kernel/stable/SHA256SUMS

git init linux-git
git -C linux-git remote add origin \
    https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git

git -C linux-git fetch --depth=1 origin \
    refs/tags/v%{kver}

git -C linux-git cat-file -e %{base_commit}^{commit}

%build
export ARCH=arm64
export LLVM=1
export LLVM_IAS=1
export KCFLAGS="-march=armv9.2-a+crypto+rng+sve2-aes+sve2-sha3+sve2-sm4+sme+rcpc3 -mgeneral-regs-only"
export JOBS=%{_smp_build_ncpus}

export BUILD_RPM=0
export BUILD_DEB=0
export STAGE_BUNDLE=1
export PACKAGE_REVISION=%{revision}
export RPM_REVISION=%{rpm_revision}

bash kernel/stable/build.sh linux-git output

%install
python3 - <<'PY'
import shutil
import sys
from pathlib import Path

sys.path.insert(0, "packaging/zenbook-a16-kernel")

from package import stage, migration_check

roots, name, release, version, support_version = stage(
    Path("output/bundle").resolve(),
    Path("rpm-payload").resolve(),
    "fedora",
)

# Validate the upstream staged bundle, independently of the RPM NEVR.
assert release == "%{krel}", (release, "%{krel}")
assert name == "%{legacy_kname}", (name, "%{legacy_kname}")
assert version == "%{kver}-%{revision}", (version, "%{kver}-%{revision}")
assert support_version == "%{bundle_version}", (support_version, "%{bundle_version}")

payload = roots["kernel"]
modules = payload / "usr/lib/modules" / release
build = modules / "build"
devel = payload / "usr/src/kernels" / release

# The upstream stage() already verified the full prepared build tree.
# Relocate it rather than reconstructing architecture-specific headers.
assert build.is_dir() and not build.is_symlink()

preexisting_dangling = {
    p.relative_to(build)
    for p in build.rglob("*")
    if p.is_symlink() and not p.exists()
}

devel.parent.mkdir(parents=True, exist_ok=True)
shutil.move(str(build), str(devel))

source_tree = Path("output/source").resolve()
doc_link = devel / "scripts/kernel-doc"

if doc_link.is_symlink() and not doc_link.exists():
    kernel_doc = devel / "tools/docs/kernel-doc"
    kernel_doc.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source_tree / "tools/docs/kernel-doc", kernel_doc)

    python_libs = source_tree / "tools/lib/python"
    if python_libs.is_dir():
        shutil.copytree(
            python_libs,
            devel / "tools/lib/python",
            dirs_exist_ok=True
        )

for path in devel.rglob("*"):
    if path.is_symlink():
        target = path.resolve()

        if not target.is_relative_to(payload.resolve()):
            raise ValueError(f"relocated header symlink escapes payload: {path}")

        if not target.exists() and path.relative_to(devel) not in preexisting_dangling:
            raise ValueError(f"relocated header symlink is broken: {path}")

if (devel / "include/config/kernel.release").read_text().strip() != release:
    raise ValueError("relocated build headers belong to another release")

# As in the Fedora/CachyOS layout, the modules RPM owns these links.
# They intentionally have no target unless -devel is installed.
build.symlink_to(f"../../../src/kernels/{release}")
source = modules / "source"
if source.is_symlink():
    source.unlink()
elif source.exists():
    raise ValueError(f"unexpected non-symlink source path: {source}")
source.symlink_to("build")

# Allocate each top-level module-directory entry exactly once.
# core owns the metadata and DTB tree used by the A16 boot hooks.
core_entries = {
    "dtb",
    "zenbook-a16-boot.json",
    "vmlinuz",
    "config",
    "System.map",
    "symvers.zst",
    "modules.builtin",
    "modules.builtin.modinfo",
    "modules.builtin.ranges",
}
for required in ("dtb", "zenbook-a16-boot.json", "kernel",
                 "modules.builtin", "modules.builtin.modinfo"):
    if not (modules / required).exists():
        raise ValueError(f"missing required staged object: {required}")

def rpm_path(p, root):
    return '"/' + str(p.relative_to(root)) + '"'

with open("core.files", "w") as core, open("modules.files", "w") as mods:
    core.write("%%dir " + rpm_path(modules, payload) + "\n")

    for path in sorted(modules.iterdir()):
        output = core if path.name in core_entries else mods
        output.write(rpm_path(path, payload) + "\n")

with open("support.files", "w") as f:
    for p in sorted(roots["support"].rglob("*")):
        if p.is_file() or p.is_symlink():
            f.write(rpm_path(p, roots["support"]) + "\n")

Path("migration-pre.sh").write_text(migration_check())
PY

mkdir -p %{buildroot}

cp -a rpm-payload/kernel/. %{buildroot}/
cp -a rpm-payload/support/. %{buildroot}/
cp -a rpm-payload/tracking/. %{buildroot}/

%pre -n %{support_name} -f migration-pre.sh

%post -n %{support_name}
/usr/lib/zenbook-a16/migrate-hooks
/usr/lib/zenbook-a16/activate-hardware

%pre -n %{kernel_name}-core
/usr/lib/zenbook-a16/package-kernel pre fedora %{krel}

# All payload packages have been installed before the post-transaction
# hook builds the initramfs and publishes the boot entry.
%posttrans -n %{kernel_name}-core
depmod -a %{krel} || exit $?
/usr/lib/zenbook-a16/package-kernel post fedora %{krel}

%posttrans -n %{kernel_name}-modules
if [ -f "/usr/lib/modules/%{krel}/modules.builtin" ] && \
   [ -f "/usr/lib/modules/%{krel}/modules.builtin.modinfo" ]; then
    depmod -a %{krel}
fi

%posttrans -n %{kernel_name}-tpm
if [ -f "%{kernel_dir}/modules.builtin" ]; then
    depmod -a %{krel}
fi

%postun -n %{kernel_name}-tpm
if [ -f "%{kernel_dir}/modules.builtin" ]; then
    depmod -a %{krel}
fi

# RPM's $1 counts all installed versions of a package NAME, not the
# number of packages for this particular uname -r. Query the release-
# specific capability instead, so removing one install-only release
# works even when other kernel releases remain installed.
%preun -n %{kernel_name}-core
count=$(rpm -q --whatprovides '%{kernel_name}-core-uname-r(%{krel})' 2>/dev/null \
    | grep -c '^%{kernel_name}-core-' || :)
if [ "${count:-0}" -le 1 ]; then
    /usr/lib/zenbook-a16/package-kernel remove-check fedora %{krel} || exit $?
fi

%postun -n %{kernel_name}-core
if ! rpm -q --whatprovides '%{kernel_name}-core-uname-r(%{krel})' >/dev/null 2>&1; then
    /usr/lib/zenbook-a16/package-kernel remove fedora %{krel}
fi

%files -n %{kernel_name}
%defattr(-,root,root,-)
/usr/share/doc/zenbook-a16-kernel

%files -n %{kernel_name}-core -f core.files
%defattr(-,root,root,-)
/boot/vmlinuz-%{krel}
/boot/config-%{krel}
/boot/dtb-%{krel}
/boot/dtbs/%{krel}
/boot/glymur/%{krel}.dtb
%license /usr/share/doc/%{legacy_kname}/LICENSE
%dir /usr/share/doc/%{legacy_kname}
/usr/share/doc/%{legacy_kname}/build.json

%files -n %{kernel_name}-modules -f modules.files
%defattr(-,root,root,-)
%exclude %{kernel_dir}/kernel/drivers/char/tpm/tpm_qcom_qsee.ko*

%files -n %{kernel_name}-tpm
%defattr(-,root,root,-)
%{kernel_dir}/kernel/drivers/char/tpm/tpm_qcom_qsee.ko*

%files -n %{kernel_name}-devel
%defattr(-,root,root,-)
%{devel_dir}

%files -n %{kernel_name}-devel-matched

%files -n %{support_name} -f support.files
%defattr(-,root,root,-)

%changelog
* Fri Jan 1 2027 Rafał Rosner - 7.3.11-23.1
- Fixed a USB-C display that stayed dark after the first suspend of each boot (0400, 0401, local). pkg22 has this bug.
- Added a restart for a display that loses its link and shows "no signal" (0409, local). With a monitor on a USB-C hub, a screen off/on left it without a picture 5 times in 24 before and 0 in 24 after.
- Shortened the freeze after unplugging a USB-C monitor while the laptop sleeps (0410–0414, #15): the desktop now responds after 2.5 seconds, and took about 7 on pkg22. 0410–0413 come from scalpel4k, and 0414 is ours.
- Fixed the system clock starting wrong on some boots (0415, local): the driver now registers the clock once the firmware can answer. 0416, from scalpel4k, makes that clock rtc0.
- Added Dmitry Baryshkov's IRQ_HPD series, v8 (0402–0408, patches 1–5, 7 and 8 of 9): USB-C displays can now tell the driver that their link has a problem, and it is trained again at once.
- Added the rest of Gianfranco Mariotti's DisplayPort hotplug series (0395–0399). It replaces our runtime PM fix 0262.
- Added Cyprien Singez's fix from #20 (0363): the link is never trained at a size that is too small for the picture.
- Added Qualcomm's display mode limits, v5 (0379–0383, 0386), and Jialin Yang's colour matrix fixes (0364, 0365).
- Updated the camera regulator support to v11 (0387–0394, replaces 0104 and 0105) and the headphone compander fix to v3 (0385, replaces 0335).
- Added Miaoqing Pan's ath12k series for switching links on Wi-Fi 7 multi-link networks (0372–0378). Untested here: we have no such access point.
- Added Gourav Kumar's error handling fixes for the video decoder (0366–0370), Liviu Nicoara's locking fix for USB-C port state (0371) and Brian Norris's speaker amplifier fix (0384).
* Wed Dec 30 2026 Rafał Rosner - 7.3.11-22.1
- Enable TPM 2.0 and EFI variable writes on both kernel branches (#44, #45)
- Fix qcom-battmgr USB-C charging loop and incorrect USB power online status (#49)
- Add two ath12k fixes for crashes during Wi-Fi firmware recovery (#46)
- Fix near-black and near-white colour reproduction at 4K 60 Hz over HDMI
- Improve DisplayPort link training, hotplug handling and EDID processing
- Update Night Light fix to v5
- Initialize the internal display with 24-bit colour depth
- Fix detection of external displays connected at power-on on the RC kernel
* Mon Dec 28 2026 Rafał Rosner - 7.3.11-21.1
- Update to Linux 7.3.11 and rebase onto upstream pkg21.
- Add experimental Qualcomm QSEECOM TPM 2.0 support.
- Split the signed TPM driver into an optional kernel-zenbook-a16-tpm package.
- Protect secure-world OOB QUP clocks to resolve TPM self-test failures
  without requiring clk_ignore_unused.
- Include upstream DisplayPort DSC/FEC, audio suspend and Wi-Fi fixes.
- Validate TPM functionality on the ASUS Zenbook A16 using a patched DTB.
* Sun Dec 27 2026 Rafal Rosner - 7.3.10-20.1
- Give RPM rebuilds distinct kernel releases for safe coexistence.
- Normalize the kernel RPM names and versioning.
- Split core, modules and external-module development files.
- Keep the existing A16 build identity and boot integration.