from argus.localization.hybrid_localizer import HybridLocalizer
from argus.localization.localizer import DeterministicLocalizer


def test_explicit_paths_ignore_excluded_parent_directories(tmp_path):
    repo = tmp_path / "tests" / "project"
    source = repo / "src" / "app.py"
    source.parent.mkdir(parents=True)
    source.write_text("pass\n", encoding="utf-8")

    assert DeterministicLocalizer(repo).extract_explicit_file_paths("src/app.py") == [source]
    assert HybridLocalizer(repo).extract_explicit_files("src/app.py") == [source]


def test_traceback_skips_external_frame_and_finds_repository_frame(tmp_path):
    repo = tmp_path / "build" / "project"
    repo.mkdir(parents=True)
    source = repo / "app.py"
    source.write_text("pass\n", encoding="utf-8")
    external = tmp_path / "external.py"
    external.write_text("pass\n", encoding="utf-8")
    traceback = f'File "{source}", line 3, in run\nFile "{external}", line 9, in call'

    candidate = DeterministicLocalizer(repo).locate_traceback_frame(traceback)
    assert candidate is not None
    assert candidate.relative_path == "app.py"
    assert candidate.line_number == 3
