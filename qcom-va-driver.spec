%global toolchain clang
%global debug_package %{nil}

Name:           qcom-va-driver
Version:        1.2.0
Release:        2%{?dist}
Summary:        VA-API backend for Qualcomm Iris stateful V4L2 devices

License:        MIT
URL:            https://github.com/radxa-pkg/qcom-va-driver
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
ExclusiveArch:  aarch64

BuildRequires:  clang
BuildRequires:  llvm
BuildRequires:  lld
BuildRequires:  meson >= 0.61
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  glslang
BuildRequires:  fastrpc-devel
BuildRequires:  ghc
BuildRequires:  ghc-syb-devel

Recommends:     mesa-vulkan-drivers

Provides:       va-driver
Provides:       libva-v4l2 = %{version}-%{release}
Obsoletes:      libva-v4l2 < %{version}-%{release}
Conflicts:      libva-v4l2

%description
Hardware video decoding and H.264/HEVC encoding through the Qualcomm
Iris stateful V4L2 M2M interface.

Supports compatible Qualcomm platforms with appropriate kernel drivers
and firmware.

Includes Hexagon CDSP/Vulkan-based video processing, GPU surface copying,
MSM and V4L2 driver aliases, and GStreamer VA environment configuration.

%prep
%autosetup

%build
%meson --wrap-mode=default -Dcdsp_vpp=enabled -Dfastrpc=system

%meson_build -j$(nproc)

%install
%meson_install

install -Dm644 packaging/environment/60-libva-v4l2.conf \
    %{buildroot}%{_prefix}/lib/environment.d/60-libva-v4l2.conf

install -Dm644 packaging/environment/libva-v4l2.sh \
    %{buildroot}%{_sysconfdir}/profile.d/libva-v4l2.sh

%files
%license LICENSE
%license %{_datadir}/licenses/%{name}/qaic/LICENSE.txt
%doc README.md

%{_libdir}/dri/qcom_drv_video.so
%{_libdir}/dri/msm_drv_video.so
%{_libdir}/dri/v4l2_drv_video.so

%{_libdir}/qcom-va-driver/
%{_prefix}/lib/dsp/cdsp/qcom-va-driver/

%{_prefix}/lib/environment.d/60-libva-v4l2.conf
%{_sysconfdir}/profile.d/libva-v4l2.sh

%changelog
* Sun Dec 20 2026 Rafał Rosner - 1.2.0-2
- Switch to Clang.
- Enable CDSP video post-processing.
- Use system FastRPC libraries.
- Package Hexagon DSP skeletons and host helper.

* Thu Dec 03 2026 Xilin Wu <sophon@radxa.com> - 1.2.0-1
- Add HEVC Main10 encoding from P010 input.
- Install qcom driver with MSM and V4L2 compatibility aliases.
- Add optional hardware tests.
- Fix misaligned DMA-BUF imports.
- Honour chroma_skew in Vulkan video processing.
- Require an initial H.264 intra picture when decoding.

* Wed Oct 28 2026 Xilin Wu <sophon@radxa.com> - 1.1.1-1
- Provide compatibility with libva-v4l2.

* Mon Oct 26 2026 Xilin Wu <sophon@radxa.com> - 1.1.0-1
- Rename package to qcom-va-driver.
- Add AV1 Main 8/10-bit decoding.
- Add Vulkan video processing and HDR10-to-SDR tone mapping.
- Improve HEVC Main10 handling and decoder recovery.