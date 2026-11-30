Name:           access-os-plymouth-theme
Version:        1.0
Release:        1%{?dist}
Summary:        Access OS Plymouth boot theme (black, red ring spinner)

License:        GPL-3.0-or-later
URL:            https://github.com/Boo15mario/access-os-plymouth-theme
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch
Requires:       plymouth-plugin-two-step
Requires:       plymouth-theme-spinner

%description
The Access OS boot theme for Plymouth: black background, a centered
red ring spinner, and a white progress bar, applied for boot, shutdown,
and reboot. It uses the two-step module; its image directory is filled
out with the stock spinner theme's neutral assets (dialog, entry, and
lock images) at install time, with the Access OS frames taking
precedence - the same merge install.sh performs.

%prep
%autosetup -n %{name}-%{version}

%build
# Nothing to build - static assets.

%install
install -Dm0644 access-os-boot/access-os-boot.plymouth \
    %{buildroot}%{_datadir}/plymouth/themes/access-os-boot/access-os-boot.plymouth
mkdir -p %{buildroot}%{_datadir}/plymouth/themes/access-os-boot/assets
cp -a access-os-boot/assets/*.png \
    %{buildroot}%{_datadir}/plymouth/themes/access-os-boot/assets/

%post
# Fill in any missing neutral assets from the stock spinner theme
# without overwriting the Access OS frames, and drop the stock
# watermark (the firmware logo is used instead) - mirrors install.sh.
if [ -d %{_datadir}/plymouth/themes/spinner ]; then
    cp -rn %{_datadir}/plymouth/themes/spinner/. \
        %{_datadir}/plymouth/themes/access-os-boot/assets/ 2>/dev/null || :
    rm -f %{_datadir}/plymouth/themes/access-os-boot/assets/watermark.png
fi

%files
%license LICENSE
%doc README.md
%{_datadir}/plymouth/themes/access-os-boot/

%changelog
* Mon Nov 30 2026 Alek Balaberda <bala.alek@gmail.com> - 1.0-1
- Initial RPM packaging of the access-os-boot Plymouth theme.
