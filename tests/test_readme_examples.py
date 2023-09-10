from pathlib import Path


def test_readme_mentions_simple_example():
    readme = Path("README.md").read_text(encoding="utf8")
    assert "examples/simple.yaml" in readme

