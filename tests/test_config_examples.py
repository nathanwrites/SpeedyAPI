from speedyapi.config_examples import find_examples_root, list_example_files


def test_examples_root_points_to_examples_dir():
    root = find_examples_root()
    assert root.name == "examples"


def test_list_example_files_returns_yaml_files(tmp_path, monkeypatch):
    fake_root = tmp_path / "examples"
    fake_root.mkdir()
    (fake_root / "one.yaml").write_text("[]", encoding="utf8")
    (fake_root / "two.txt").write_text("nope", encoding="utf8")

    monkeypatch.setattr("speedyapi.config_examples.find_examples_root", lambda: fake_root)

    files = list_example_files()
    assert [f.name for f in files] == ["one.yaml"]

