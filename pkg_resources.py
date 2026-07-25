import os
import importlib.util
import site


def resource_filename(package, resource):
    # Try to find package spec
    try:
        spec = importlib.util.find_spec(package)
        if spec:
            # If package is a package, get its directory
            if spec.submodule_search_locations:
                base = spec.submodule_search_locations[0]
            else:
                base = os.path.dirname(spec.origin)
            return os.path.join(base, resource)
    except Exception:
        pass

    # Fallback: search site-packages
    try:
        for p in site.getsitepackages():
            candidate = os.path.join(p, package, resource)
            if os.path.exists(candidate):
                return candidate
    except Exception:
        pass

    # As last resort, return resource path unchanged
    return resource
