import pkgutil
import robosuite.utils as utils

print("Submodules in robosuite.utils:")
for importer, modname, ispkg in pkgutil.iter_modules(utils.__path__, utils.__name__ + "."):
        print(f"  {modname}")
