# openalea.archimedlightpy

[![Docs](https://readthedocs.org/projects/openalea.archimedlightpy/badge/?version=latest)](https://openalea.archimedlightpy.readthedocs.io/)
[![Build Status](https://github.com/openalea/ArchimedLightPy/actions/workflows/openalea_ci.yml/badge.svg)](https://github.com/openalea/ArchimedLightPy/actions/workflows/openalea_ci.yml)
[![License](https://img.shields.io/badge/License--CeCILL-C-blue)](https://www.cecill.info/licences/Licence_CeCILL-C_V1-en.html)
[![Anaconda-Server Badge](https://anaconda.org/openalea3/openalea.archimedlightpy/badges/version.svg)](https://anaconda.org/openalea3/openalea.archimedlightpy)

## Description

`openalea.archimedlightpy` is a `Python` wrapper around the `Julia` package
`ArchimedLight.jl`, available [here](https://github.com/ARCHIMED-platform/ArchimedLight.jl)
(documentation [here](https://vezy.github.io/ArchimedLight.jl/stable/)). It computes light
interception, based on the ARCHIMED model first written in JAVA. The package is designed
to be used in the context of plant architecture analysis.

> **Note**
>
> This package is based on the implementation of the `diffeqpy` package available
> [here](https://github.com/SciML/diffeqpy/tree/master).

## Installation

Although it relies on `Julia`, it is not mandatory to have `Julia` installed on your
machine. The package will download the `Julia` binaries for you if it can't find it.

```bash
mamba create -n archimedlight -c openalea3 -c conda-forge openalea.archimedlightpy
mamba activate archimedlight
```

## Usage

A minimal example:

```python
from openalea.archimedlightpy import archimed

# archimed exposes the ArchimedLight.jl API, e.g.:
# sim, meteo = archimed.read_simulation("path/to/config.yml")
# step = archimed.run_light(sim, row)
```

See the [documentation](https://openalea.archimedlightpy.readthedocs.io/) for more examples.

## Documentation

- [Latest documentation](https://archimedlightpy.readthedocs.io/)
- [API reference](https://archimedlightpy.readthedocs.io/en/latest/api.html)

## License

This project is released under the [CeCILL-C](https://www.cecill.info/licences/Licence_CeCILL-C_V1-en.html)
license.

## Contributing

Please read the [Contributing](CONTRIBUTING.md) guidelines and the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Changelog

See the [Changelog](CHANGELOG.md).

## Citation

If you use this package in a scientific publication, please cite it using the information
in the [CITATION.cff](CITATION.cff) file.
