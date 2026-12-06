
%global debug_package %{nil}
%{!?pkgver: %global pkgver 1.9.3}

Name:           canon-ivec-driver
Version:        %{pkgver}
Release:        1%{?dist}
Summary:        Open-source Canon PIXMA and MAXIFY printer driver
License:        GPL-3.0-or-later
URL:            https://github.com/noble6/canon-universal-driver
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/canon-universal-driver-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  cups-devel
BuildRequires:  libusb1-devel
BuildRequires:  pkgconf-pkg-config
BuildRequires:  python3
BuildRequires:  cups
BuildRequires:  cups-filters
BuildRequires:  ghostscript

Requires:       cups
Requires:       cups-filters
Requires:       ghostscript
Requires:       python3
Requires:       libusb1
Requires:       bash

Recommends:     libnotify
Suggests:       python3-pyside6
Suggests:       sane-backends
Suggests:       sane-airscan

%description
Open-source Canon IVEC printer driver providing native CUPS
printing, printer-specific PPD profiles, maintenance utilities,
printer notifications and guided duplex printing.

Unofficial Fedora package built from the original upstream source.

%prep
%autosetup -n canon-universal-driver-%{version}

%build
%make_build

%check
make check

%install
make install \
    DESTDIR="%{buildroot}" \
    PREFIX=/usr \
    SERVERBIN=/usr/lib/cups \
    UDEVDIR=/usr/lib/udev \
    SYSCONFDIR=/etc

%post
systemd-tmpfiles --create /usr/lib/tmpfiles.d/canon-ivec.conf 2>/dev/null || :
udevadm control --reload-rules 2>/dev/null || :

%files
%license LICENSE

%{_bindir}/canonctl
%{_bindir}/canon-ivec-*
%{_bindir}/canon-photo-print

/usr/lib/cups/filter/rastertocanonivec
/usr/lib/cups/filter/cmdtocanonivec

%attr(0700,root,root) /usr/lib/cups/backend/canonivec

%{_datadir}/ppd/canon-ivec
%{_datadir}/applications/canon-photo-print.desktop
%{_datadir}/kio/servicemenus/canon-*.desktop

/usr/lib/tmpfiles.d/canon-ivec.conf
/usr/lib/udev/rules.d/71-canon-ivec.rules

%config(noreplace) /etc/xdg/autostart/canon-ivec-notify.desktop

%{_datadir}/doc/canon-ivec-driver
