%global commit 221d2fd8f3136a0aa7695a2bdf2c16ce4fbd5485
%global shortcommit 221d2fd

Name:           resources
Version:        51.0
Release:        2.git%{shortcommit}%{?dist}
Summary:        Keep an eye on system resources
License:        GPL-3.0-or-later
URL:            https://gitlab.gnome.org/GNOME/Incubator/resources
Source0:        %{url}/-/archive/%{commit}/%{name}-%{commit}.tar.gz

Packager:       Rafał Rosner <kontakt@rafi67000.xyz>

# Qualcomm Snapdragon support
Patch:          0001-cpu-sysfs-topology.patch
Patch:          0002-cpu-qcom-temperature.patch
Patch:          0003-gpu-msm-support.patch
Patch:          0004-gpu-msm-telemetry.patch

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  cargo
BuildRequires:  ninja-build
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(libsoup-3.0)

Requires:       cairo
Requires:       graphene
Requires:       gtk4
Requires:       hicolor-icon-theme
Requires:       libadwaita
Requires:       libgcc
Requires:       polkit

%description
Resources is a simple yet powerful monitor for your system resources
and processes, written in Rust and using GTK 4 and libadwaita for its GUI.
It is capable of displaying usage and details of your CPU, memory, GPUs,
NPUs, network interfaces and block devices. It is also capable of listing
and terminating running graphical applications as well as processes.

Resources is not a program that will try to display every single possible
piece of information about each tiny part of your device. Instead, it aims
to strike a balance between information richness, user-friendliness and a
balanced user interface — showing you most of the information most
of you need most of the time.

%prep
%autosetup -n %{name}-%{commit} -p1

%conf
%meson

%build
%meson_build

%install
%meson_install
%find_lang resources

%files -f resources.lang
%doc README.md
%license LICENSE

%{_bindir}/resources
%{_libexecdir}/resources/resources-adjust
%{_libexecdir}/resources/resources-kill
%{_libexecdir}/resources/resources-processes

%{_datadir}/applications/org.gnome.Resources.desktop
%{_datadir}/glib-2.0/schemas/org.gnome.Resources.gschema.xml
%{_datadir}/polkit-1/actions/org.gnome.Resources.policy
%{_datadir}/resources/resources.gresource

%{_datadir}/icons/hicolor/scalable/apps/org.gnome.Resources.svg
%{_datadir}/icons/hicolor/symbolic/apps/org.gnome.Resources-symbolic.svg
%{_datadir}/metainfo/org.gnome.Resources.metainfo.xml

%changelog
* Tue Dec 29 2026 Rafał Rosner <kontakt@rafi67000.xyz> - 51.0-2.git221d2fd
- Update to upstream snapshot 221d2fd.
- Add CPU topology detection through sysfs.
- Add KVM virtualization detection on AArch64.
- Add Qualcomm CPU thermal sensor support.
- Introduce dedicated Qualcomm MSM GPU backend.
- Support Adreno GPU utilization through DRM fdinfo.
- Add Qualcomm GPU temperature and frequency monitoring.
- Add Qualcomm GPU manufacturer identification.

* Fri Nov 13 2026 Dave Vasilevsky <dave@vasilevsky.ca>
- Update for version 51.0

* Sat May 16 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial commit