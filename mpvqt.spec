Summary:	QML wrapper for libmpv
Name:	mpvqt
Version:	1.2.1
Release:	1
License:	LGPL-2.1-only OR LGPL-3.0-only OR MIT
Group:		Multimedia/Video
Url:	https://invent.kde.org/libraries/mpvqt
Source0:	https://download.kde.org/stable/mpvqt/mpvqt-%{version}.tar.xz
BuildRequires:	cmake >= 3.16
BuildRequires:	make
BuildRequires:	python
BuildRequires:	qt6-qtbase-theme-gtk3
BuildRequires:	cmake(ECM) >= 6.15.0
BuildRequires:	cmake(Qt6Core) >= 6.12.0
BuildRequires:	cmake(Qt6DBus)
BuildRequires:	cmake(Qt6Qml)
BuildRequires:	cmake(Qt6Quick)
BuildRequires:	pkgconfig(gl)
BuildRequires:	pkgconfig(mpv)
BuildRequires:	pkgconfig(vulkan)
 
%description
MpvQt is a libmpv wrapper for Qt Quick 2/Qml.

%files
%license LICENSES/LGPL* LICENSES/LicenseRef-KDE* LICENSES/MIT.txt
%doc README.md
%{_libdir}/libMpvQt.so.1{,.*}
%{_libdir}/libMpvQt.so.4
%{_libdir}/qt6/metatypes/qt6mpvqt_metatypes.json

#-----------------------------------------------------------------------------
 
%package devel
Summary:	Development files for %{name}
Group:		Development/C++
Requires:		%{name}%{?_isa} = %{version}-%{release}
Requires:		cmake(Qt6Quick)
Requires:		pkgconfig(mpv)

%description devel
Development headers and link library for building packages which use %{name}.
 
%files devel
%{_includedir}/MpvQt/
%{_libdir}/libMpvQt.so
%{_libdir}/cmake/MpvQt/

#-----------------------------------------------------------------------------

%prep
%autosetup -p1


%build
%cmake
%make_build


%install
%make_install -C build
