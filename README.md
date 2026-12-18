# openalea.archimedlightpy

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
mamba create -n archimedlight -c conda-forge python
mamba activate archimedlight
mamba install -c conda-forge xxx xxx (julia)  # if you want to install a local version of julia in the environment
git clone https://github.com/openalea/archimedlightPy.git 
cd ArchimedLightPy
pip install -e
```

or directly 

```bash
git clone https://github.com/openalea/archimedlightPy.git 
cd ArchimedLightPy
mamba env create -f environment.yaml
```

The `Julia` binaries and the `ArchimedLight.jl` dependancy are managed with
[`juliapkg`](https://github.com/JuliaPy/juliapkg). By default they are downloaded and
installed automatically the first time the package is used, which can take a while
(download + pre-compilation).

Alternatively, you can install them in advance at package-install time:

- with `conda`/`mamba`, they are installed automatically when the package is installed
  (a post-link script runs `archimedlightpy-install`),
- with `pip`, run the `archimedlightpy-install` command (or
  `python -m openalea.archimedlightpy.install`) after installing the package:

```bash
pip install .
archimedlightpy-install
```

This downloads `Julia` and the `ArchimedLight.jl` dependancy into the current project
(in the `pyjuliapkg/` folder) so that later imports are fast.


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
