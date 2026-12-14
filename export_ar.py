"""Export the two WebXR examples using the local ipyvolume AR fork and bundled JS."""
import bz2
from html import escape
from pathlib import Path

import ipyvolume as ipv
import ipyvuetify as v
import ipywidgets as widgets
import numpy as np
from ipywidgets.embed import dependency_state, embed_snippet

ROOT = Path(__file__).resolve().parent


def export(filename, title, controls=()):
    container = ipv.gcc()
    container.panels = [0]
    views = [*controls, container]
    state = dependency_state(views, drop_defaults=False)
    # The AR fork's Vue templates predate the bundled loader's CommonJS contract.
    for model in state.values():
        if model["model_module"] == "jupyter-vue" and model["model_name"] == "TemplateModel":
            template = model["state"]["template"]
            model["state"]["template"] = template.replace("module.export =", "module.exports =", 1)
    snippet = embed_snippet(
        views, state=state,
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
    # Same galaxy stream as ipyvolume's animation notebook. Limit instances
    # for mobile GPUs, where the native cat mesh is costlier than the arrow.
    dataset = Path(ipv.__file__).resolve().parents[1] / "datasets" / "stream-animation.npy.bz2"
    if dataset.is_file():
        with bz2.open(dataset) as source:
            stream = np.load(source)
    else:
        stream = ipv.datasets.animated_stream.fetch().data
    samples = stream[:, :50, :64].astype(np.float32, copy=False)
    quiver = ipv.quiver(*samples, size=7, color="#af3b32", description="Orbiting particles")
    playback = ipv.animation_control(quiver, sequence_length=samples.shape[1], interval=200, add=False)
    play, slider = playback.children
    play._repeat = True
    slider.description = "Frame"
    playback.layout.flex_flow = "row wrap"
    marker = v.BtnToggle(mandatory=True, v_model="arrow", children=[
        v.Btn(value="arrow", children=["Arrows"]),
        v.Btn(value="cat", children=["Cats"]),
    ])
    widgets.jsdlink((marker, "v_model"), (quiver, "geo"))
    export("ar_scatter_test.html", "Animated galaxy stream", controls=(marker, playback))


if __name__ == "__main__":
    main()
