Name:           chkconfig
Version:        1.32
Release:        1%{?dist}
Summary:        A system tool for maintaining the /etc/rc*.d hierarchy
Summary(ru):    Утилита для управления запуском служб в системах на базе Linux

License:        GPL-2.0-only
URL:            https://github.com/fedora-sysv/chkconfig
Source0:        https://github.com/fedora-sysv/chkconfig/archive/refs/tags/%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       libselinux
Requires:       libsepol
Requires:       newt
Requires:       popt
Requires:       slang
Requires:       systemd

BuildRequires:  gettext-devel
BuildRequires:  newt-devel
BuildRequires:  popt-devel
%if %{with bootstrap}
BuildRequires:  libselinux-devel
BuildRequires:  systemd-devel
%endif

Conflicts:      initscripts <= 5.30-1

%description
chkconfig is a system utility for updating and querying runlevel information for
system services. It manages the symbolic links under /etc/rc.d to simplify
enabling and disabling SysV init scripts.

%description -l ru
chkconfig — системная утилита для управления информацией о запуске служб по
уровням выполнения (runlevel). Она управляет символическими ссылками в /etc/rc.d,
упрощая включение и отключение SysV init-скриптов.

%package -n ntsysv
Summary:        Text-mode system service management utility
Summary(ru):    Утилита для управления службами системы в текстовом режиме
Requires:       chkconfig

%description -n ntsysv
ntsysv provides a text-mode interface for managing system services on systems
that use chkconfig. It allows enabling and disabling services in an interactive
terminal UI.

%description -l ru -n ntsysv
ntsysv предоставляет текстовый интерфейс для управления службами в системах,
использующих chkconfig. Позволяет интерактивно включать и отключать службы в
терминальном интерфейсе.

%prep
%autosetup

%build
%make_build

%install
%make_install MANDIR=%{_mandir} SBINDIR=%{_sbindir}

ln -sv rc.d/init.d %{buildroot}%{_sysconfdir}/init.d

mkdir -p %{buildroot}%{_sysconfdir}/rc.d/init.d \
         %{buildroot}%{_sysconfdir}/rc.d/rc{0..6}.d \
         %{buildroot}%{_sysconfdir}/chkconfig.d

for n in 0 1 2 3 4 5 6; do
    ln -s rc.d/rc${n}.d %{buildroot}%{_sysconfdir}/rc${n}.d
done

%find_lang %{name}

%clean
rm -rf %{buildroot}

%files -f %{name}.lang
%license COPYING
%dir %{_sysconfdir}/alternatives
%{_sbindir}/chkconfig
%{_sbindir}/update-alternatives
%{_sbindir}/alternatives
%{_sysconfdir}/chkconfig.d
%exclude %{_sysconfdir}/init.d
%{_sysconfdir}/rc.d
%{_sysconfdir}/rc.d/init.d
%{_sysconfdir}/rc[0-6].d
%{_sysconfdir}/rc.d/rc[0-6].d
# %dir %{_sharedstatedir}/alternatives
%{_mandir}/*/chkconfig*
%{_mandir}/*/update-alternatives*
%{_mandir}/*/alternatives*
%{_libdir}/systemd/systemd-sysv-install

%files -n ntsysv
%{_sbindir}/ntsysv
%{_mandir}/*/ntsysv.8*

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 1.32-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
