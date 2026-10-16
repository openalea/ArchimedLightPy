from __future__ import annotations

import sys

from . import load_julia_packages

load_julia_packages("ArchimedLight")
from juliacall import Main

archimed = Main.seval("""
    module _archimed
      using ArchimedLight
    end
    _archimed
                 """)
sys.modules[__name__] = archimed  # mutate myself
