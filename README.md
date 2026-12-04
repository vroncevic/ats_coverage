# Generate code coverage and update README.md

<img align="right" src="https://raw.githubusercontent.com/vroncevic/ats_coverage/dev/docs/ats_coverage_logo.png" width="25%">

**ats_coverage** is toolset for generation of code coverage and update README.md.

Developed in **[python](https://www.python.org/)** code.

The README is used to introduce the modules and provide instructions on
how to install the modules, any machine dependencies it may have and any
other information that should be provided before the modules are installed.

[![ats_coverage python checker](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_python_checker.yml/badge.svg)](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_python_checker.yml) [![ats_coverage package checker](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_package_checker.yml/badge.svg)](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_package.yml) [![ats_coverage interface checker](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_interface_checker.yml/badge.svg)](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_interface_checker.yml) [![ats_coverage isp checker](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_isp_checker.yml/badge.svg)](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_isp_checker.yml) [![ats_coverage srp checker](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_srp_checker.yml/badge.svg)](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_srp_checker.yml) [![GitHub issues open](https://img.shields.io/github/issues/vroncevic/ats_coverage.svg)](https://github.com/vroncevic/ats_coverage/issues) [![GitHub contributors](https://img.shields.io/github/contributors/vroncevic/ats_coverage.svg)](https://github.com/vroncevic/ats_coverage/graphs/contributors)

<!-- START doctoc generated TOC please keep comment here to allow auto update -->
<!-- DON'T EDIT THIS SECTION, INSTEAD RE-RUN doctoc TO UPDATE -->
**Table of Contents**

- [🚀 Installation](#-installation)
    - [Install using pip](#install-using-pip)
    - [Install using build](#install-using-build)
    - [Install using docker](#install-using-docker)
- [📦 Dependencies](#-dependencies)
- [📁 Tool structure](#-tool-structure)
- [📊 Code coverage](#-code-coverage)
- [📚 Docs](#-docs)
- [👥 Contributing](#-contributing)
- [📄 Copyright and licence](#-copyright-and-licence)

<!-- END doctoc generated TOC please keep comment here to allow auto update -->

### 🚀 Installation
Used next development environment

![debian linux os](https://raw.githubusercontent.com/vroncevic/ats_coverage/dev/docs/debtux.png)

[![ats_coverage python3 build](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_python3_build.yml/badge.svg)](https://github.com/vroncevic/ats_coverage/actions/workflows/ats_coverage_python3_build.yml)

Currently there are three ways to install package
* Install process based on using pip mechanism
* Install process based on build mechanism
* Install process based on docker mechanism

##### Install using pip

**ats_coverage** is located at **[pypi.org](https://pypi.org/project/ats_coverage/)**.

You can install by using pip

```bash
# python3
pip3 install ats_coverage
```

##### Install using build

Navigate to release **[page](https://github.com/vroncevic/ats_coverage/releases/)** download and extract release archive.

To install **ats_coverage** type the following

```bash
tar xvzf ats_coverage-x.y.z.tar.gz
cd ats_coverage-x.y.z/
# python3
wget https://bootstrap.pypa.io/get-pip.py
python3 get-pip.py
python3 -m pip install --upgrade pip setuptools packaging build
pip3 install -r requirements.txt
python3 -m build --no-isolation --wheel
pip3 install ./dist/ats_coverage-*-py3-none-any.whl
rm -f get-pip.py
chmod 755 /usr/local/lib/python3.10/dist-packages/usr/local/bin/ats_coverage_run.py
ln -s /usr/local/lib/python3.10/dist-packages/usr/local/bin/ats_coverage_run.py /usr/local/bin/ats_coverage_run.py
```

##### Install using docker

You can use Dockerfile to create image/container.

### 📦 Dependencies
**ats_coverage** requires next modules and libraries

* [coverage - Code coverage measurement for Python.](https://pypi.org/project/coverage/)

### 📁 Tool structure
**ats_coverage** is based on OOP.

Tool structure

<details>
<summary>Structure</summary>

```bash
    ats_coverage/
         ├── core/
         │   ├── __init__.py
         │   ├── model/
         │   │   ├── coverage_entry.py
         │   │   ├── coverage_report.py
         │   │   ├── doc_markers.py
         │   │   ├── exit_code.py
         │   │   ├── __init__.py
         │   │   ├── report_keys.py
         │   │   └── tree_snapshot.py
         │   └── service/
         │       ├── icoverage_doc_updater.py
         │       ├── icoverage_orchestrator.py
         │       ├── icoverage_runner.py
         │       ├── imodule_path_resolver.py
         │       ├── __init__.py
         │       ├── ipath_validator.py
         │       ├── ireport_loader.py
         │       ├── istructure_doc_updater.py
         │       ├── itest_runner.py
         │       ├── itree_builder.py
         │       ├── orchestrator.py
         │       └── orchestrator_dependencies.py
         ├── entrypoint.py
         ├── factory.py
         ├── infrastructure/
         │   ├── coverage_runner.py
         │   ├── csv_coverage_updater.py
         │   ├── __init__.py
         │   ├── json_report_loader.py
         │   ├── markdown_structure_updater.py
         │   ├── module_path_resolver.py
         │   ├── path_validator.py
         │   ├── readme_coverage_updater.py
         │   ├── rst_structure_updater.py
         │   ├── test_runner.py
         │   └── tree_builder.py
         ├── __init__.py
         ├── provides.py
         └── py.typed

     5 directories, 36 files
```
</details>

### 📊 Code coverage
<details>
<summary>Coverage</summary>

| Name | Stmts | Miss | Cover |
|------|-------|------|-------|
| `ats_coverage/__init__.py` | 9 | 0 | 100%|
| `ats_coverage/core/__init__.py` | 9 | 0 | 100%|
| `ats_coverage/core/model/__init__.py` | 9 | 0 | 100%|
| `ats_coverage/core/model/coverage_entry.py` | 16 | 0 | 100%|
| `ats_coverage/core/model/coverage_report.py` | 15 | 0 | 100%|
| `ats_coverage/core/model/doc_markers.py` | 20 | 0 | 100%|
| `ats_coverage/core/model/exit_code.py` | 14 | 0 | 100%|
| `ats_coverage/core/model/report_keys.py` | 17 | 0 | 100%|
| `ats_coverage/core/model/tree_snapshot.py` | 15 | 0 | 100%|
| `ats_coverage/core/service/__init__.py` | 9 | 0 | 100%|
| `ats_coverage/core/service/icoverage_doc_updater.py` | 15 | 0 | 100%|
| `ats_coverage/core/service/icoverage_orchestrator.py` | 15 | 0 | 100%|
| `ats_coverage/core/service/icoverage_runner.py` | 14 | 0 | 100%|
| `ats_coverage/core/service/imodule_path_resolver.py` | 15 | 0 | 100%|
| `ats_coverage/core/service/ipath_validator.py` | 14 | 0 | 100%|
| `ats_coverage/core/service/ireport_loader.py` | 17 | 0 | 100%|
| `ats_coverage/core/service/istructure_doc_updater.py` | 15 | 0 | 100%|
| `ats_coverage/core/service/itest_runner.py` | 15 | 0 | 100%|
| `ats_coverage/core/service/itree_builder.py` | 16 | 0 | 100%|
| `ats_coverage/core/service/orchestrator.py` | 39 | 0 | 100%|
| `ats_coverage/core/service/orchestrator_dependencies.py` | 24 | 0 | 100%|
| `ats_coverage/entrypoint.py` | 24 | 0 | 100%|
| `ats_coverage/factory.py` | 33 | 0 | 100%|
| `ats_coverage/infrastructure/__init__.py` | 9 | 0 | 100%|
| `ats_coverage/infrastructure/coverage_runner.py` | 43 | 0 | 100%|
| `ats_coverage/infrastructure/csv_coverage_updater.py` | 37 | 0 | 100%|
| `ats_coverage/infrastructure/json_report_loader.py` | 62 | 0 | 100%|
| `ats_coverage/infrastructure/markdown_structure_updater.py` | 61 | 0 | 100%|
| `ats_coverage/infrastructure/module_path_resolver.py` | 32 | 0 | 100%|
| `ats_coverage/infrastructure/path_validator.py` | 33 | 0 | 100%|
| `ats_coverage/infrastructure/readme_coverage_updater.py` | 65 | 0 | 100%|
| `ats_coverage/infrastructure/rst_structure_updater.py` | 54 | 0 | 100%|
| `ats_coverage/infrastructure/test_runner.py` | 27 | 0 | 100%|
| `ats_coverage/infrastructure/tree_builder.py` | 49 | 0 | 100%|
| `ats_coverage/provides.py` | 14 | 0 | 100%|
| **Total** | 875 | 0 | 100% |

</details>

### 📚 Docs
[![Documentation Status](https://readthedocs.org/projects/ats-coverage/badge/?version=latest)](https://ats-coverage.readthedocs.io/en/latest/?badge=latest)

More documentation and info at

* [ats_coverage.readthedocs.io](https://ats-coverage.readthedocs.io)
* [www.python.org](https://www.python.org/)

### 👥 Contributing
[Contributing to ats_coverage](CONTRIBUTING.md)

### 📄 Copyright and licence
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0) [![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

Copyright (C) 2024 - 2027 by [vroncevic.github.io/ats_coverage](https://vroncevic.github.io/ats_coverage)

**ats_coverage** is free software; you can redistribute it and/or modify
it under the same terms as Python itself, either Python version 3.x or,
at your option, any later version of Python 3 you may have available.

Lets help and support PSF.

[![Python Software Foundation](https://raw.githubusercontent.com/vroncevic/ats_coverage/dev/docs/psf-logo-alpha.png)](https://www.python.org/psf/)

[![Donate](https://www.paypalobjects.com/en_US/i/btn/btn_donateCC_LG.gif)](https://www.python.org/psf/donations/)
