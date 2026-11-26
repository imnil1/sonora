# Packages the executable that .github/workflows/fedora-rpm.yml compiles from
# source. The binary and its assets are staged into SOURCES by the workflow, so
# there is nothing to build here and no BuildRequires to resolve.
#
# Written from packaging/aur/sonora-bin/PKGBUILD, which ships the same file set.

%global debug_package %{nil}
%global __strip /bin/true
%global __os_install_post %{nil}

Name:           sonora
Version:        %{?sonora_version}%{!?sonora_version:0.0.0}
Release:        1%{?dist}
Summary:        A native, familiar music streaming client

License:        GPL-3.0-or-later
URL:            https://github.com/sonorahq/sonora
Source0:        sonora
Source1:        sonora-assets.tar.gz

Requires:       alsa-lib
Requires:       fontconfig
Requires:       hicolor-icon-theme
Requires:       libxcb
Requires:       libxkbcommon
Requires:       libxkbcommon-x11
Requires:       vulkan-loader

%description
Stream from your favorite services and play local files, all in one native
app. Built with Rust and GPUI.

This is a local build of the upstream source at
https://github.com/sonorahq/sonora and is not affiliated with the Sonora
project or any streaming service.

%prep
rm -rf %{_builddir}/assets
mkdir -p %{_builddir}/assets
tar -xzf %{SOURCE1} -C %{_builddir}/assets

%build

%install
install -Dpm 755 %{SOURCE0} %{buildroot}%{_bindir}/sonora

install -Dpm 644 %{_builddir}/assets/sonora.desktop \
    %{buildroot}%{_datadir}/applications/sonora.desktop
install -Dpm 644 %{_builddir}/assets/sonora.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/sonora.svg

for size in 16 22 24 32 48 64 128 256 512; do
    install -Dpm 644 %{_builddir}/assets/icons/${size}x${size}/apps/sonora.png \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/sonora.png
done

install -Dpm 644 %{_builddir}/assets/completions/sonora.bash \
    %{buildroot}%{_datadir}/bash-completion/completions/sonora
install -Dpm 644 %{_builddir}/assets/completions/sonora.zsh \
    %{buildroot}%{_datadir}/zsh/site-functions/_sonora
install -Dpm 644 %{_builddir}/assets/completions/sonora.fish \
    %{buildroot}%{_datadir}/fish/vendor_completions.d/sonora.fish

install -Dpm 644 %{_builddir}/assets/COPYING \
    %{buildroot}%{_datadir}/licenses/sonora/LICENSE
install -Dpm 644 %{_builddir}/assets/THIRD-PARTY.md \
    %{buildroot}%{_datadir}/licenses/sonora/THIRD-PARTY.md
install -Dpm 644 %{_builddir}/assets/LICENSE.Inter \
    %{buildroot}%{_datadir}/licenses/sonora/LICENSE.Inter

for licence in %{_builddir}/assets/icon-licenses/*/LICENSE; do
    pack=$(basename "$(dirname "$licence")")
    install -Dpm 644 "$licence" \
        %{buildroot}%{_datadir}/licenses/sonora/icons/LICENSE.${pack}
done

%files
%{_bindir}/sonora
%{_datadir}/applications/sonora.desktop
%{_datadir}/icons/hicolor/*/apps/sonora.*
%{_datadir}/bash-completion/completions/sonora
%{_datadir}/zsh/site-functions/_sonora
%{_datadir}/fish/vendor_completions.d/sonora.fish
%{_datadir}/licenses/sonora/LICENSE
%{_datadir}/licenses/sonora/THIRD-PARTY.md
%{_datadir}/licenses/sonora/LICENSE.Inter
%{_datadir}/licenses/sonora/icons

%changelog
* Thu Nov 26 2026 nil <imnil1@users.noreply.github.com> - %{version}-1
- Local build of the upstream release.
