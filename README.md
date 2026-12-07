# Access OS Plymouth Theme

The Plymouth boot theme for Access OS, a Fedora Remix based on Fedora 45.

Black background. The boot screen shows the Access OS ring and logo
(yellow bubble-style strokes in an orange ring). The progress bar sits
at the bottom of the screen — the standard 30px bar, red track with a
white fill — and that placement is global, so boot, shutdown, and
reboot all use it. On shutdown and reboot the logo shows with the bar
below it and the percent-complete text just under the bar.

## Package
- Published as the RPM `access-os-plymouth-theme` in the COPR repo
  `boo15mario/access-os`; current version is **1.0-3** (the first
  published build was 1.0-1).
- The theme ships in the Access OS image (since Build 5) and is the
  image's default Plymouth theme (`Theme=access-os-boot` in
  `plymouthd.conf`).

On a Fedora system:
```
sudo dnf copr enable boo15mario/access-os
sudo dnf install access-os-plymouth-theme
```

## Requirements
- Plymouth installed and enabled.
- Root privileges (`sudo`) to install the theme and rebuild initramfs.

## Install (from source)
1) From the repo root, run:
```
sudo ./install.sh
```
This copies the theme to `/usr/share/plymouth/themes/access-os-boot`, overlays custom spinner frames (`access-os-boot/assets/`), and runs `plymouth-set-default-theme -R access-os-boot` to rebuild initramfs.

2) Reboot to see the theme.

## Verify Installation
- Check the theme is in initramfs:
```
sudo lsinitrd /boot/initramfs-$(uname -r).img | grep access-os-boot
```
- After boot or shutdown, inspect Plymouth logs for errors:
```
journalctl -b | grep -i plymouth
```

## Updating the Theme
- Edit assets or `access-os-boot/access-os-boot.plymouth` as needed.
- Re-run:
```
sudo ./install.sh
```
- Reboot to apply changes.

## Revert/Uninstall
- Switch back to a stock theme (e.g., spinner):
```
sudo plymouth-set-default-theme -R spinner
```
- Optionally remove installed files:
```
sudo rm -rf /usr/share/plymouth/themes/access-os-boot
```

## Notes
- The theme uses the `two-step` module only; no script plugin is required.
- Spinner frames are `animation-*.png` and `throbber-*.png` in `access-os-boot/assets/`; update both sets if you regenerate visuals.
- On shutdown and reboot the Access OS logo is shown as the two-step watermark, rasterized from `access-os-boot/assets/access-os-logo.svg` at package build time.
