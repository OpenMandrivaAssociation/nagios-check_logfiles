# The plugin is a perl script installed under the arch libdir.
%define debug_package %{nil}

Name:		nagios-check_logfiles
Version:	4.2
Release:	1
Summary:	Check log files for specific patterns
Group:		Networking/Other
License:	GPLv2+
URL:		https://github.com/lausser/check_logfiles
# https://github.com/lausser/check_logfiles/archive/refs/tags/4.2.tar.gz
Source0:	check_logfiles-%{version}.tar.gz

BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	gawk
BuildRequires:	make
BuildRequires:	perl

%description
check_logfiles is a Nagios plugin which scans log files for specific
patterns. 4.2 folds the perl search modules into one plugin script and
adds journald, ipmitool, and dmesg searches.

%prep
%setup -q -n check_logfiles-%{version}

%build
autoreconf -fi
%configure --libexecdir=%{_libdir}/nagios/plugins --with-nagios-user=root --with-nagios-group=root
%make

%install
%makeinstall_std

%files
%{_libdir}/nagios/plugins/check_logfiles
