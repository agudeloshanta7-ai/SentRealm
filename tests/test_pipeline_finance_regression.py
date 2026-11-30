"""Regression coverage for the real finance manuscript that exposed over-splitting."""

from pathlib import Path

from sentrealm_core import Settings, preprocess
from sentrealm_core.pipeline.line_count import count_line_chars

_SAMPLE = (
    Path(__file__).resolve().parent.parent
    / "examples"
    / "manuscripts"
    / "finance"
    / "01-interest-rate-cuts.md"
)


def test_finance_sample_avoids_quote_and_particle_fragments() -> None:
    raw = _SAMPLE.read_text(encoding="utf-8")
    body = raw.split("\n\n", 1)[1].strip()
    settings = Settings(preset="custom", max_chars=10, min_chars=5)

    result = preprocess(body, settings)
    lines = result.processed.splitlines()
    short_lines = [line for line in lines if count_line_chars(line) < 5]

    assert lines[0] == "每当降息两个字登上新闻"
    assert "降息" not in lines
    assert "普通人的" not in lines
    assert "资金价格" not in lines
    # 强候选标点（逗号/分号/冒号）小句豁免 min_chars 且必切：请注意/相反/所以/他会问 等
    # 作者停顿单独成行；引号剥离与助词误切的碎片（降息/普通人的/资金价格）仍不得成行（见上）。
    assert short_lines == [
        "请注意",
        "现实中",
        "这个时候",
        "所以",
        "例如",
        "降息后",
        "反过来",
        "因此",
        "相反",
        "先看负债",  # 原文中的完整短句，不是自动误切。
        "所以",
        "降息以后",
        "什么会涨",
        "他会问",
    ]
    assert result.line_count < 300
