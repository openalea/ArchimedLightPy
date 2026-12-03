# Usage

`openalea.archimedlightpy` wraps the Julia package `ArchimedLight.jl`. Import the
`archimed` module to access the ArchimedLight API:

```python
from openalea.archimedlightpy import archimed

# archimed exposes the ArchimedLight.jl API, for instance:
# sim, meteo = archimed.read_simulation("path/to/config.yml")
# row = archimed.first(meteo)
# step = archimed.run_light(sim, row)
```

See the [example notebook](examples/notebooks/example.ipynb) for a complete minimal run.
