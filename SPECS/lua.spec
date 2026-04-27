%global major_version            5.4

# RU: Если вы увеличиваете major_version, включите бутстрепинг и скорректируйте соответствующим образом.
# EN: If you bump major_version, enable bootstrapping and adjust accordingly.
%global bootstrap                0
%global bootstrap_major_version  5.4
%global bootstrap_version        %{bootstrap_major_version}.6

Name:           lua
Version:        5.4.7
Release:        1%{?dist}
Summary:        Lua - a lightweight, embeddable scripting language with high performance
Summary(ru):    Lua — легковесный и встраиваемый язык программирования с высокой производительностью
License:        MIT
URL:            https://www.lua.org
Source0:        https://www.lua.org/ftp/%{name}-%{version}.tar.gz
Patch0:         https://www.linuxfromscratch.org/patches/blfs/12.2/lua-5.4.7-shared_library-1.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  readline-devel

Requires:       readline
Requires:       %{name}-libs = %{version}-%{release}

%description
Lua is a lightweight, high-level scripting language designed for embedding
into applications to provide extensibility and flexibility. It supports
procedural, object-oriented, functional and metaprogramming styles and is
known for its simplicity and efficiency. This package provides the core Lua
interpreter and tools.

%description -l ru
Lua — легковесный высокоуровневый язык сценариев, разработанный для
встраивания в приложения и обеспечения расширяемости. Поддерживает
процедурный, объектно-ориентированный, функциональный и метапрограммный стили
и известен своей простотой и эффективностью. Пакет содержит интерпретатор и
основные инструменты Lua.

%package        devel
Summary:        Development files for the Lua programming language
Summary(ru):    Файлы разработки для языка программирования Lua
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains headers, pkg-config metadata and linker symlinks
needed to build software against Lua.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы, данные pkg-config и линковочные
симлинки, необходимые для сборки программ, использующих Lua.

%package        libs
Summary:        Lua shared libraries for development and runtime
Summary(ru):    Разделяемые библиотеки Lua для разработки и выполнения программ
Conflicts:      %{name} < 5.4.4-5

%description -n %{name}-libs
This subpackage provides the shared Lua libraries required by applications and
language bindings.

%description -l ru -n %{name}-libs
Подпакет содержит разделяемые библиотеки Lua, необходимые для работы программ
и языковых привязок.

%prep
%setup -q -n %{name}-%{version}

# RU: Макрос %patch имеет fuzz=0 и может завершаться ошибкой, поэтому применяем патч вручную.
# EN: The %patch macro uses fuzz=0 and may fail, so apply the patch manually.
patch -Np1 -i %{PATCH0}

%build
make VERBOSE=1 %{?_smp_mflags} linux

%install
make install %{?_smp_mflags} \
    INSTALL_TOP=%{buildroot}%{_prefix} \
    TO_LIB="liblua.so liblua.so.%{major_version} liblua.so.%{version}" \
    INSTALL_DATA="cp -d" \
    INSTALL_MAN=%{buildroot}%{_mandir}/man1

install -vdm 755 %{buildroot}%{_libdir}/pkgconfig

cat > %{buildroot}%{_libdir}/pkgconfig/%{name}.pc << "EOF"
V=5.4
R=5.4.7

prefix=/usr
INSTALL_BIN=${prefix}/bin
INSTALL_INC=${prefix}/include
INSTALL_LIB=${prefix}/lib
INSTALL_MAN=${prefix}/share/man/man1
INSTALL_LMOD=${prefix}/share/lua/${V}
INSTALL_CMOD=${prefix}/lib/lua/${V}
exec_prefix=${prefix}
libdir=${exec_prefix}/lib
includedir=${prefix}/include

Name: Lua
Description: An Extensible Extension Language
Version: ${R}
Requires:
Libs: -L${libdir} -llua -lm -ldl
Cflags: -I${includedir}
EOF

%if 0%{?with_check}
%check
make test %{?_smp_mflags}
%endif

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%clean
rm -rf %{buildroot}

%files
%defattr(-,root,root,-)
%{_bindir}/*

%files -n %{name}-libs
%defattr(-,root,root,-)
%attr(755,root,root) %{_libdir}/liblua.so.*

%files -n %{name}-devel
%defattr(-,root,root,-)
%{_includedir}/*
%{_libdir}/pkgconfig/%{name}.pc
%{_libdir}/liblua.so
%{_mandir}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 5.4.7-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
