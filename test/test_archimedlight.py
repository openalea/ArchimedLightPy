def test_archimed():
    from pathlib import Path

    from juliacall import Main as jl

    from openalea.archimedlightpy import archimed

    repo_root = jl.seval('normpath(joinpath(dirname(pathof(ArchimedLight)), ".."))')
    config = str(Path(repo_root) / "example_2" / "config.yml")

    sim, meteo = archimed.read_simulation(config)
    scene = sim.scene
    models = sim.models
    options = sim.options
    row = jl.first(meteo)
    step = archimed.run_light(sim, row)
    print(step)
