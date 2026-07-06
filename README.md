# ArchimedLightPy

[![Actions Status][actions-badge]][actions-link]
[![Documentation Status][rtd-badge]][rtd-link]

[![PyPI version][pypi-version]][pypi-link]
[![Conda-Forge][conda-badge]][conda-link]
[![PyPI platforms][pypi-platforms]][pypi-link]

[![GitHub Discussion][github-discussions-badge]][github-discussions-link]

<!-- SPHINX-START -->

This `Python` package is a wrapper around the `Julia` package `ArchimedLight.jl` available [here](https://github.com/ARCHIMED-platform/ArchimedLight.jl) (documentation [here](https://vezy.github.io/ArchimedLight.jl/stable/)) which is a package for computing light interception, based on the ARCHIMED model first written in JAVA. The package is designed to be used in the context of plant architecture analysis.

> **Note**
>
> This package is still in development and should be used with caution. It is meant to be a proof of concept !

> **Note**
>
> This package is based on the implementation of the `diffeqpy` package available [here](https://github.com/SciML/diffeqpy/tree/master)

## Installation

### Pixi (recommanded)

[Install Pixi](https://pixi.prefix.dev/latest/installation/), then clone the `ArchimedLightPy` repo: `git clone https://github.com/openalea-incubator/ArchimedLightPy.git` and simply run:

```bash
pixi run load # will simply try to load the package
pixi run test # will run a minmal test : https://vezy.github.io/ArchimedLight.jl/stable/getting_started/#Minimal-Run
```

### Conda / Mamba

Build yourself a dedicated `conda` environment. Although it relies on `Julia`, it is not mandatory to have `Julia` installed on your machine. The package will download the `Julia` binaries for you if it can't find it.

```bash
conda create -n ArchimedLightPy python=3.12
conda activate ArchimedLightPy
conda add -c conda-forge xxx xxx (julia) ... # if you want to install a local version of julia in the environment
git clone https://github.com/openalea-incubator/ArchimedLightPy.git
cd ArchimedLightPy
pip install -e .
```

Then you're ready to go ! (First time you run the package, it will download the `Julia` binaries and dependancies, and pre-compile the packages, so it might take a while)

<!-- prettier-ignore-start -->
[actions-badge]:            https://github.com/openalea-incubator/ArchimedLightPy/workflows/CI/badge.svg
[actions-link]:             https://github.com/openalea-incubator/ArchimedLightPy/actions
[conda-badge]:              https://img.shields.io/conda/vn/conda-forge/ArchimedLightPy
[github-discussions-badge]: https://img.shields.io/static/v1?label=Discussions&message=Ask&color=blue&logo=github
[github-discussions-link]:  https://github.com/openalea-incubator/ArchimedLightPy/discussions
[pypi-link]:                https://pypi.org/project/ArchimedLightPy/
[pypi-platforms]:           https://img.shields.io/pypi/pyversions/ArchimedLightPy
[pypi-version]:             https://img.shields.io/pypi/v/ArchimedLightPy
[rtd-badge]:                https://readthedocs.org/projects/ArchimedLightPy/badge/?version=latest
[rtd-link]:                 https://ArchimedLightPy.readthedocs.io/en/latest/?badge=latest

<!-- prettier-ignore-end -->
