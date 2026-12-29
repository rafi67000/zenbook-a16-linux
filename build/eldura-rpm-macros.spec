Name:           eldura-rpm-macros
Version:        1.0
Release:        1%{?fedora:.eldura%{fedora}}
Summary:        RPM build macros for Eldura Linux
License:        MIT
Vendor:         Eldura Linux
Packager:       Rafał Rosner <kontakt@rafi67000.xyz>

Source0:        macros.eldura

BuildArch:      noarch
Requires:       rpm

%description
RPM macro definitions providing distribution branding,
vendor identification and release suffixes for Eldura Linux
package builds.

%prep

%build

%install
install -Dpm0644 %{SOURCE0} \
    %{buildroot}%{rpmmacrodir}/macros.eldura

%files
%{rpmmacrodir}/macros.eldura

%changelog
* Tue Dec 29 2026 Rafał Rosner <kontakt@rafi67000.xyz> - 1.0-1
- Initial Eldura Linux RPM macro definitions.