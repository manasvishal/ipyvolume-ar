"""Export the two WebXR examples using the local ipyvolume AR fork and bundled JS."""
from html import escape
from pathlib import Path

import ipyvolume as ipv
import numpy as np
from ipywidgets.embed import dependency_state, embed_snippet

ROOT = Path(__file__).resolve().parent


def export(filename, title):
    container = ipv.gcc()
    container.panels = [0]
    state = dependency_state(container, drop_defaults=False)
    # The AR fork's Vue templates predate the bundled loader's CommonJS contract.
    for model in state.values():
        if model["model_module"] == "jupyter-vue" and model["model_name"] == "TemplateModel":
            template = model["state"]["template"]
            model["state"]["template"] = template.replace("module.export =", "module.exports =", 1)
    snippet = embed_snippet(
        container, state=state,
        drop_defaults=False, requirejs=False, embed_url="js/embed-amd_v0.20.1.js",
    )
    page = (ROOT / "ar_demo.template.html").read_text(encoding="utf-8")
    page = page.replace("{title}", escape(title)).replace("{snippet}", snippet)
    (ROOT / filename).write_text(page, encoding="utf-8")


def main():
    ipv.figure(width=320, height=380)
    ipv.examples.klein_bottle(show=False, color="#137c80")
    export("ar_test.html", "Klein bottle")

    ipv.figure(width=320, height=380)
    x, y, z = np.random.default_rng(42).uniform(-1, 1, (3, 1000))
    ipv.scatter(x, y, z, size=2.5, marker="sphere", color="#405acb")
    export("ar_scatter_test.html", "3D scatter")


if __name__ == "__main__":
    main()
