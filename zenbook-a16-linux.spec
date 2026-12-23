%global revision 20
%global branch pkg20-staging
%global kver 7.3.10
%global build_date 20261222
%global base_commit ea5adf2e9e933a41805de530979d773340ee0cc0
%global krel %{kver}-ZenbookA16-%{build_date}-final1-a16pkg%{revision}+
%global kname kernel-zenbook-a16-%{kver}-zenbooka16-%{build_date}-final1-a16pkg%{revision}+

%global __os_install_post %{nil}
%global debug_package %{nil}

Name:           zenbook-a16-kernel
Version:        %{build_date}.%{revision}
Release:        0%{?dist}
Summary:        Linux kernel bring-up for ASUS Zenbook A16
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

Requires:       %{kname} = %{version}-%{release}

%description
Tracking package for the ASUS Zenbook A16 Linux kernel bring-up.
Previous kernel versions are retained for rollback.

%package -n %{kname}
Summary:        Versioned ASUS Zenbook A16 Linux kernel
AutoReqProv:    no
Requires:       zenbook-a16-support >= %{version}
Requires(pre):  zenbook-a16-support >= %{version}
Provides:       installonlypkg(kernel)
Provides:       zenbook-a16-dsp-abi = 1

%description -n %{kname}
Linux kernel, modules, device tree and external module build
headers for the ASUS Zenbook A16 with Qualcomm Snapdragon X2.

%package -n zenbook-a16-support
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

%description -n zenbook-a16-support
Hardware configuration, firmware verification, boot integration,
audio configuration and initramfs hooks for the ASUS Zenbook A16.

%prep
%setup -q -n zenbook-a16-linux-%{branch}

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

bash kernel/stable/build.sh linux-git output

%install
python3 - <<'PY'
import sys
from pathlib import Path

sys.path.insert(0, "packaging/zenbook-a16-kernel")

from package import stage, migration_check

roots, name, release, version = stage(
    Path("output/bundle").resolve(),
    Path("rpm-payload").resolve(),
    "fedora"
)

assert release == "%{krel}"
assert name == "%{kname}"
assert version == "%{version}"

with open("support.files", "w") as f:
    for p in sorted(roots["support"].rglob("*")):
        if p.is_file() or p.is_symlink():
            f.write("/" + str(p.relative_to(
                roots["support"])) + "\n")

Path("migration-pre.sh").write_text(migration_check())
PY

mkdir -p %{buildroot}

cp -a rpm-payload/kernel/. %{buildroot}/
cp -a rpm-payload/support/. %{buildroot}/
cp -a rpm-payload/tracking/. %{buildroot}/

%pre -n zenbook-a16-support -f migration-pre.sh

%post -n zenbook-a16-support
/usr/lib/zenbook-a16/migrate-hooks
/usr/lib/zenbook-a16/activate-hardware

%pre -n %{kname}
/usr/lib/zenbook-a16/package-kernel pre fedora %{krel}

%post -n %{kname}
/usr/lib/zenbook-a16/package-kernel post fedora %{krel}

%preun -n %{kname}
if [ "$1" = 0 ]; then
    /usr/lib/zenbook-a16/package-kernel remove-check fedora %{krel}
fi

%postun -n %{kname}
if [ "$1" = 0 ]; then
    /usr/lib/zenbook-a16/package-kernel remove fedora %{krel}
fi

%files
%defattr(-,root,root,-)
/usr/share/doc/zenbook-a16-kernel

%files -n %{kname}
%defattr(-,root,root,-)
/usr/lib/modules/%{krel}
/boot/vmlinuz-%{krel}
/boot/config-%{krel}
/boot/dtb-%{krel}
/boot/dtbs/%{krel}
/boot/glymur/%{krel}.dtb
/usr/share/doc/%{kname}

%files -n zenbook-a16-support -f support.files
%defattr(-,root,root,-)