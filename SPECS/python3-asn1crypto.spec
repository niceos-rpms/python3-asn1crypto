%global pypi_name asn1crypto

Name:           python3-%{pypi_name}
Version:        1.5.1
Release:        1%{?dist}
Summary:        Library for working with ASN.1 and DER in Python
Summary(ru):    Библиотека для работы с ASN.1 и DER в Python
License:        MIT
URL:            https://pypi.python.org/project/asn1crypto/
Source0:        https://files.pythonhosted.org/packages/source/a/%{pypi_name}/%{pypi_name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel

Requires:       python3

%description
asn1crypto is a Python library for parsing and serializing ASN.1 structures and
DER-encoded data commonly used in cryptography and certificates.

%description -l ru
asn1crypto — библиотека Python для разбора и сериализации структур ASN.1 и данных
в кодировке DER, часто используемых в криптографии и сертификатах.

%prep
%autosetup -n %{pypi_name}-%{version} -p1

# RU: В upstream setup.py есть логика, ссылающаяся на tests; удаляем, чтобы сборка была стабильной.
# EN: Upstream setup.py contains logic referencing tests; remove it to keep the build stable.
sed -i '/if os.path.exists(os.path.join(PACKAGE_ROOT, '\''tests'\'')):/,/test_suite = '\''%s_tests.make_suite'\'' % PACKAGE_NAME/d' setup.py
sed -i '/tests_require=tests_require,/d' setup.py
sed -i '/test_suite=test_suite,/d' setup.py

%build
%pyproject_wheel

%install
%pyproject_install

%files
%{python3_sitelib}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.5.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
