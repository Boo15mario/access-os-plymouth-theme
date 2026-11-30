#!/usr/bin/env bash
set -euo pipefail

# Install the Access OS boot theme and set it as default.

theme_name="access-os-boot"
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
src_dir="${script_dir}/${theme_name}"
dst_dir="/usr/share/plymouth/themes/${theme_name}"
assets_dst="${dst_dir}/assets"
spinner_src="/usr/share/plymouth/themes/spinner"

if [[ ! -d "${src_dir}" ]]; then
  echo "Theme sources not found at ${src_dir}" >&2
  exit 1
fi

sudo mkdir -p "${assets_dst}"

# Copy neutral spinner assets (no-clobber: the theme's own frames and
# its watermark - the Access OS logo - take precedence).
sudo cp -rn "${spinner_src}/." "${assets_dst}/"
# Rasterize the logo watermark if it is missing and rsvg-convert exists.
if [[ ! -f "${assets_dst}/watermark.png" && -f "${src_dir}/assets/access-os-logo.svg" ]] && command -v rsvg-convert >/dev/null 2>&1; then
  sudo rsvg-convert -w 512 -h 512 -o "${assets_dst}/watermark.png" "${src_dir}/assets/access-os-logo.svg"
fi
# Override spinner frames with our custom circle animation.
sudo cp -a "${src_dir}/assets/." "${assets_dst}/"

sudo install -m 644 "${src_dir}/${theme_name}.plymouth" "${dst_dir}/${theme_name}.plymouth"
sudo plymouth-set-default-theme -R "${theme_name}"

echo "Installed ${theme_name} to ${dst_dir} with the Access OS logo watermark and set as default."
