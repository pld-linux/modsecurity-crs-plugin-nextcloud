#
# Conditional build:
%bcond_without	tests		# parse plugin together with installed CRS

%define		plugin_name	nextcloud-rule-exclusions-plugin
Summary:	OWASP CRS rule-exclusion plugin for Nextcloud
Summary(pl.UTF-8):	Plugin OWASP CRS z wyjątkami reguł dla Nextclouda
Name:		modsecurity-crs-plugin-nextcloud
Version:	1.8.0
Release:	1
License:	Apache v2.0
Group:		Networking/Daemons/HTTP
Source0:	https://github.com/coreruleset/%{plugin_name}/archive/v%{version}/%{plugin_name}-%{version}.tar.gz
# Source0-md5:	4cbc37d8950a276bbfbb20fb4276b99f
Patch0:		crs-pipe-format.patch
URL:		https://github.com/coreruleset/nextcloud-rule-exclusions-plugin
%if %{with tests}
# for modsec-rules-check and the CRS chain the plugin is parsed with
BuildRequires:	libmodsecurity
BuildRequires:	modsecurity-crs
%endif
Requires:	modsecurity-crs
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Official OWASP Core Rule Set plugin with rule exclusions for Nextcloud,
reducing CRS false positives on Nextcloud installations (including
WebDAV and sync client traffic).

%description -l pl.UTF-8
Oficjalny plugin OWASP Core Rule Set z wyjątkami reguł dla Nextclouda,
zmniejszający liczbę fałszywych alarmów CRS na instalacjach Nextclouda
(w tym ruch WebDAV i klientów synchronizacji).

%prep
%setup -q -n %{plugin_name}-%{version}
%patch -P0 -p1

%build
%if %{with tests}
# same load order as a real deployment: setup, plugin config/before, rules
modsec-rules-check \
	%{_datadir}/modsecurity-crs/crs-setup.conf.example \
	plugins/nextcloud-rule-exclusions-config.conf \
	plugins/nextcloud-rule-exclusions-before.conf \
	%{_datadir}/modsecurity-crs/rules/*.conf
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_datadir}/modsecurity-crs/plugins
cp -p plugins/nextcloud-rule-exclusions-{config,before}.conf \
	$RPM_BUILD_ROOT%{_datadir}/modsecurity-crs/plugins

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%{_datadir}/modsecurity-crs/plugins/nextcloud-rule-exclusions-config.conf
%{_datadir}/modsecurity-crs/plugins/nextcloud-rule-exclusions-before.conf
