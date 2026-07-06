import sys

from . import load_julia_packages

archimed, _ = load_julia_packages("ArchimedLight", "PythonCall")
sys.modules[__name__] = archimed  # mutate myself
