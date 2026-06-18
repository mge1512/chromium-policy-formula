#
# spec file for package chromium-policy-formula
#
# Copyright (c) 2026 Matthias G. Eckermann
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.


%define fname chromium-policy

Name:           %{fname}-formula
Version:        0.1.0
Release:        0
Summary:        Salt formula to manage Chromium-family (Chrome/Chromium/Edge) policies
License:        Apache-2.0
Group:          System/Management
URL:            https://github.com/mge1512/chromium-policy-formula
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch
Requires:       salt-master
%if 0%{?suse_version}
Supplements:    susemanager
%endif

%description
A Salt formula with a SUSE Multi-Linux Manager / Uyuni form to manage
Chromium-family enterprise policies (Google Chrome, Chromium and Microsoft
Edge) on Linux. One form configures any combination of the three browsers,
writing flat JSON policy files into each browser's managed or recommended
policy directory.

%prep
%setup -q

%build

%install
install -d %{buildroot}%{_datadir}/susemanager/formulas/states/%{fname}
install -d %{buildroot}%{_datadir}/susemanager/formulas/metadata/%{fname}
install -m 0644 states/init.sls   %{buildroot}%{_datadir}/susemanager/formulas/states/%{fname}/init.sls
install -m 0644 states/map.jinja  %{buildroot}%{_datadir}/susemanager/formulas/states/%{fname}/map.jinja
install -m 0644 metadata/form.yml     %{buildroot}%{_datadir}/susemanager/formulas/metadata/%{fname}/form.yml
install -m 0644 metadata/metadata.yml %{buildroot}%{_datadir}/susemanager/formulas/metadata/%{fname}/metadata.yml

%files
%license LICENSE
%doc README.md
%dir %{_datadir}/susemanager/formulas
%dir %{_datadir}/susemanager/formulas/states
%dir %{_datadir}/susemanager/formulas/metadata
%{_datadir}/susemanager/formulas/states/%{fname}
%{_datadir}/susemanager/formulas/metadata/%{fname}

%changelog
