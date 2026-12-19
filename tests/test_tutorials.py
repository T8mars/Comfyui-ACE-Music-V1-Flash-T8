"""Check the teaching graphs and offline downloads without a model or backend."""

import base64
import json
import re

import pytest

from amf.assets import ROOT
from amf.labels import TITLES
from tools.build_lesson_page import Downloads, TEMPLATE, render

LESSONS = ROOT / "tutorials"
DEMOS = sorted((LESSONS / "workflows").glob("*.json"))
TEMPLATES = sorted((LESSONS / "templates").glob("*.json"))


def test_tutorial_inventory():
    assert [p.name.split()[0] for p in DEMOS] == sorted([f"{i:02d}" for i in range(1, 15)] + ["07B"])
    assert [p.name.split()[0] for p in TEMPLATES] == ["19", "24", "24B", "25", "26"]
    assert len({json.loads(p.read_bytes())["id"] for p in DEMOS + TEMPLATES}) == 20


@pytest.mark.parametrize("path", DEMOS + TEMPLATES, ids=lambda p: p.name.split()[0])
def test_tutorial_graph(path):
    graph = json.loads(path.read_bytes())
    nodes = {n["id"]: n for n in graph["nodes"]}
    links = {link[0] for link in graph["links"]}
    assert len(nodes) == len(graph["nodes"])
    assert len(links) == len(graph["links"])
    for node in nodes.values():
        if node["type"].startswith("AMF_"):
            assert node["type"][4:] in TITLES
        for slot in node.get("inputs", []):
            assert slot["link"] is None or slot["link"] in links
        for slot in node.get("outputs", []):
            assert set(slot["links"] or []) <= links
    for link, src, out, dst, idx, kind in graph["links"]:
        origin = nodes[src]["outputs"][out]
        target = nodes[dst]["inputs"][idx]
        assert link in origin["links"] and link == target["link"]
        assert origin["type"] in (kind, "*") and target["type"] in (kind, "*")


def test_tutorial_defaults():
    def values(code, name):
        graph = next(path for path in DEMOS + TEMPLATES if path.name.startswith(code + " "))
        return [n["widgets_values"] for n in json.loads(graph.read_bytes())["nodes"] if n["type"] == name]

    assert values("08", "GetItemFromList") == [[0], [-1]]
    for lesson, source in [("09", "01"), ("10", "05"), ("12", "02"), ("14", "02")]:
        keyword = values(lesson, "AMF_History")[0][0]
        assert keyword and keyword in values(source, "AMF_Generate")[0][0]
    for code in ("19", "25"):
        assert values(code, "AMF_LoadLoRA")[0][::2] == ["", "(use adapter ID)"]
    assert values("26", "AMF_DualLoRA")[0][::2] == ["(none)", "(none)"]
    for code, module in [("24", "music"), ("24B", "dit")]:
        assert values(code, "LoadAudio") == [[""], [""]]
        assert values(code, "AMF_RecordingData")[0][0] == module
        assert values(code, "AMF_TrainLoRA")[0][16:] == [False, ""]


def test_offline_downloads(tmp_path):
    links = Downloads()
    links.feed(TEMPLATE.read_text("utf-8"))
    links.close()
    demos = {p.name: p for p in DEMOS if not p.name.startswith("07B ")}
    assert {p.name for p in links.paths.values() if p.parent.name == "工作流"} == set(demos)
    assert len(links.paths) == 27
    for name, relative in links.paths.items():
        target = tmp_path / relative
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes(demos[name].read_bytes() if name in demos else name.encode())
    page = render(tmp_path)
    files = json.loads(re.search(r'id="files">(.*?)</script>', page)[1])
    assert files.keys() == links.paths.keys()
    for name, path in links.paths.items():
        assert base64.b64decode(files[name]) == (tmp_path / path).read_bytes()
