#!/usr/bin/env python3
"""TABI+ 9-Step Master Deliverables & SOP Hard-Gate Validator (Gates ①-⑨).

Enforces docs/tabi_plus/DELIVERABLES_AND_SOP.md across upstream specs and
per-lesson deliverables (L01-L08). Exits 1 on ANY violation and exits 0
("SOP GATE PASSED: 0 violations.") only when all applicable gates pass.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

LESSONS: Tuple[str, ...] = ("L01", "L02", "L03", "L04", "L05", "L06", "L07", "L08")

BANNED_N4_PATTERNS: Tuple[str, ...] = (
    "たいんですが",
    "てもいいですか",
    "ても いいですか",
    "ていただけませんか",
)

N4_RULE_EXEMPT_KEYWORDS: Tuple[str, ...] = (
    "禁止",
    "一切使わず",
    "混ぜない",
    "混入ゼロ",
    "混入を防ぐ",
    "N4",
)

NAME_META_RULE_KEYWORDS: Tuple[str, ...] = (
    "禁止",
    "露出させない",
    "含めない",
    "混入ゼロ",
)

# Unicode-escaped so the validator source itself never triggers literal hygiene greps
PERSONAL_NAME_REGEXES: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("EN personal name", re.compile("\\b(R\u0069o|R\u0079ota)\\b")),
    ("Katakana personal name", re.compile("\u30ea\u30e7\u30a6\u30bf")),
    (
        "Hiragana personal name",
        re.compile("(?<![あ-んー])\u308a\u304a(?![あ-んー一-龠])"),
    ),
)

_RUN_DOMAIN_PAT = "\\.run\\." + "app\\b"
RAW_RUN_HOST_DOC_RE = re.compile("[A-Za-z0-9-]+" + _RUN_DOMAIN_PAT, re.IGNORECASE)
RAW_RUN_HOST_HTML_RE = re.compile(_RUN_DOMAIN_PAT, re.IGNORECASE)
SPEECH_SYNTHESIS_RE = re.compile(
    r"\b(?:speechSynthesis|SpeechSynthesisUtterance)\b"
)
SEPARATE_STAFF_TTS_RE = re.compile(
    r"(?:c[12]_staff\.mp3|staff_(?:prompt|tts)[A-Za-z0-9_-]*\.mp3|\bSTAFF_AUDIO\b)"
)
STALE_WIDE_REF_ASSIGN_RE = re.compile(
    r"(?:image_references\s*:\s*\[KEYFRAME_CLEAN\]|"
    r"Image\s+Ref(?:s|erences)\*?\*?\s*:\s*`?\[\s*\"L[0-9xX]{2}_keyframe_clean\.png\"\s*\])"
)

LOCKED_STORYBOARD_IDS: Dict[str, str] = {
    "L01": "1IgM3OjdyQWtd7kGDPVUSui12jhDi2HhT",
    "L02": "14wc0NQZRzTv-OGQLkuREtQRRyzkd7Vnf",
    "L03": "1XMDekK31MxO9FpbMeTkVCfbcheGYWc9B",
    "L04": "1Xz_dROwcSA3GFsIqS2BKxkOBf9oEQGUU",
    "L05": "1DeQ9-DnBuiQxC5M8voEXaFBJ3OXAuDDK",
    "L06": "1qy3Rar2wjW4WVLkNxu_YA3XG33PoRD8v",
    "L07": "1MIoxWvCj-RpJZNO3GsMPH3CX4SOPmer4",
    "L08": "1Twjzyhzfouj4r3Rs3JF1BCaJLtb5UwEJ",
}


def is_name_meta_rule_line(line: str) -> bool:
    return any(kw in line for kw in NAME_META_RULE_KEYWORDS)


def is_n4_meta_rule_line(line: str) -> bool:
    return any(kw in line for kw in N4_RULE_EXEMPT_KEYWORDS)


def scan_personal_names(
    rel_path: str,
    text: str,
    violations: List[str],
    gate_label: str,
    allow_meta_rule_lines: bool = True,
) -> None:
    for lineno, line in enumerate(text.splitlines(), start=1):
        if allow_meta_rule_lines and is_name_meta_rule_line(line):
            continue
        for label, regex in PERSONAL_NAME_REGEXES:
            match = regex.search(line)
            if match:
                violations.append(
                    f"{gate_label}: Personal name violation ({label} '{match.group(0)}') "
                    f"in {rel_path}:{lineno}"
                )


def extract_lesson_sections(l1_text: str) -> Dict[str, List[Tuple[int, str]]]:
    sections: Dict[str, List[Tuple[int, str]]] = {}
    current_lesson: Optional[str] = None
    heading_re = re.compile(r"^##\s+(L0[1-8])\b")
    for lineno, line in enumerate(l1_text.splitlines(), start=1):
        m = heading_re.match(line)
        if m:
            current_lesson = m.group(1)
            sections.setdefault(current_lesson, [])
        if current_lesson is not None:
            sections[current_lesson].append((lineno, line))
    return sections


def check_gate_1(repo_root: Path, violations: List[str]) -> None:
    sop_path = repo_root / "docs" / "tabi_plus" / "DELIVERABLES_AND_SOP.md"
    l1_path = repo_root / "docs" / "tabi_plus" / "L1_SCRIPTS_L01_L08.md"
    l0_path = repo_root / "docs" / "tabi_plus" / "L0_CURRICULUM.md"

    for required in (sop_path, l1_path, l0_path):
        if not required.is_file():
            violations.append(
                f"Gate ①: Missing required upstream file: {required.relative_to(repo_root)}"
            )

    if l1_path.is_file():
        l1_text = l1_path.read_text(encoding="utf-8")
        sections = extract_lesson_sections(l1_text)
        for lesson in LESSONS:
            if lesson not in sections:
                violations.append(
                    f"Gate ①: Missing {lesson} section in docs/tabi_plus/L1_SCRIPTS_L01_L08.md"
                )

        for true_a1_lesson in ("L01", "L02", "L03", "L04"):
            for lineno, line in sections.get(true_a1_lesson, []):
                if is_n4_meta_rule_line(line):
                    continue
                for pat in BANNED_N4_PATTERNS:
                    if pat in line:
                        violations.append(
                            f"Gate ①: Banned N4 pattern '{pat}' in {true_a1_lesson} "
                            f"(docs/tabi_plus/L1_SCRIPTS_L01_L08.md:{lineno})"
                        )

    if l0_path.is_file():
        l0_text = l0_path.read_text(encoding="utf-8")
        for lesson in LESSONS:
            if not re.search(rf"\b{lesson}\b", l0_text):
                violations.append(
                    f"Gate ①: Missing {lesson} entry in docs/tabi_plus/L0_CURRICULUM.md"
                )
        for lineno, line in enumerate(l0_text.splitlines(), start=1):
            if is_n4_meta_rule_line(line):
                continue
            for pat in BANNED_N4_PATTERNS:
                if pat in line:
                    violations.append(
                        f"Gate ①: Banned N4 pattern '{pat}' in "
                        f"docs/tabi_plus/L0_CURRICULUM.md:{lineno}"
                    )

    md_candidates: List[Path] = []
    tabi_docs_dir = repo_root / "docs" / "tabi_plus"
    if tabi_docs_dir.is_dir():
        md_candidates.extend(sorted(tabi_docs_dir.glob("*.md")))
    for extra in (
        repo_root / "AUTONOMOUS_GOAL.md",
        repo_root / "docs" / "PRODUCTION_RULES.md",
    ):
        if extra.is_file():
            md_candidates.append(extra)

    for md_file in md_candidates:
        rel = str(md_file.relative_to(repo_root))
        text = md_file.read_text(encoding="utf-8")
        scan_personal_names(
            rel_path=rel,
            text=text,
            violations=violations,
            gate_label="Gate ①",
            allow_meta_rule_lines=True,
        )
        for lineno, line in enumerate(text.splitlines(), start=1):
            m = RAW_RUN_HOST_DOC_RE.search(line)
            if m:
                violations.append(
                    f"Gate ①: Raw cloud service URL/host '{m.group(0)}' in {rel}:{lineno}"
                )


def check_gate_2(repo_root: Path, violations: List[str]) -> None:
    search_files: List[Path] = []
    goal_path = repo_root / "AUTONOMOUS_GOAL.md"
    if goal_path.is_file():
        search_files.append(goal_path)
    tabi_docs_dir = repo_root / "docs" / "tabi_plus"
    if tabi_docs_dir.is_dir():
        search_files.extend(sorted(tabi_docs_dir.glob("*.md")))

    if not search_files:
        violations.append(
            "Gate ②: No upstream governance/docs files found to verify locked storyboard IDs"
        )
        return

    combined_corpus = "\n".join(
        p.read_text(encoding="utf-8") for p in search_files
    )
    for lesson, drive_id in LOCKED_STORYBOARD_IDS.items():
        if drive_id not in combined_corpus:
            violations.append(
                f"Gate ②: Missing locked 6-frame 20s Storyboard Drive ID for {lesson} ({drive_id})"
            )

    prompt_files = (
        repo_root / "docs" / "tabi_plus" / "PROMPT_TEMPLATES.md",
        repo_root / "docs" / "tabi_plus" / "L01_STORYBOARD_AND_PROMPTS.md",
        repo_root / "docs" / "tabi_plus" / "L02_L08_STORYBOARDS_AND_PROMPTS.md",
    )
    for pf in prompt_files:
        if not pf.is_file():
            continue
        rel = str(pf.relative_to(repo_root))
        lines = pf.read_text(encoding="utf-8").splitlines()
        in_video_cut_1_section = False
        for lineno, line in enumerate(lines, start=1):
            if line.startswith("## ") or line.startswith("### ") or line.startswith("#### "):
                in_video_cut_1_section = "VIDEO_CUT_1" in line or "Template F" in line
            if "# Optional 2-cut 20s extension" in line:
                violations.append(
                    f"Gate ②: Stale '# Optional 2-cut 20s extension' drift in {rel}:{lineno}"
                )
            if ("VIDEO_CUT_1" in line or in_video_cut_1_section) and STALE_WIDE_REF_ASSIGN_RE.search(line):
                violations.append(
                    f"Gate ②: VIDEO_CUT_1 Image Refs still points to wide KEYFRAME_CLEAN "
                    f"instead of 1m POV poster + 20s storyboard in {rel}:{lineno}"
                )


def check_gate_4(repo_root: Path, lesson: str, violations: List[str]) -> None:
    l0x = lesson.lower()
    poster_path = repo_root / "assets" / "img" / f"tabi_{l0x}_pov_poster.jpg"
    rel = f"assets/img/tabi_{l0x}_pov_poster.jpg"
    if not poster_path.is_file():
        violations.append(f"Gate ④ ({lesson}): Missing 1m POV poster {rel}")
        return
    size = poster_path.stat().st_size
    if size < 20000:
        violations.append(
            f"Gate ④ ({lesson}): POV poster {rel} is too small ({size} bytes < 20000 bytes)"
        )


def check_gate_7(repo_root: Path, lesson: str, violations: List[str]) -> None:
    l0x = lesson.lower()
    audio_dir = repo_root / "assets" / "audio" / f"tabi_{l0x}"
    rel_dir = f"assets/audio/tabi_{l0x}"
    if not audio_dir.is_dir():
        violations.append(f"Gate ⑦ ({lesson}): Missing audio directory {rel_dir}/")
        return
    mp3_files = sorted(p for p in audio_dir.glob("*.mp3") if p.is_file())
    if len(mp3_files) < 9:
        violations.append(
            f"Gate ⑦ ({lesson}): {rel_dir}/*.mp3 has only {len(mp3_files)} file(s) (requires >= 9)"
        )
    empty_files = [p.name for p in mp3_files if p.stat().st_size == 0]
    if empty_files:
        violations.append(
            f"Gate ⑦ ({lesson}): Empty 0-byte MP3 file(s) in {rel_dir}/: {', '.join(empty_files)}"
        )


def check_gate_8(
    repo_root: Path, lesson: str, min_duration: float, violations: List[str]
) -> None:
    l0x = lesson.lower()
    video_path = repo_root / "assets" / "video" / f"tabi_{l0x}_pov.mp4"
    rel = f"assets/video/tabi_{l0x}_pov.mp4"
    if not video_path.is_file():
        violations.append(f"Gate ⑧ ({lesson}): Missing POV video {rel}")
        return

    ffprobe_bin = shutil.which("ffprobe")
    if not ffprobe_bin:
        violations.append(
            f"Gate ⑧ ({lesson}): 'ffprobe' binary not found in PATH to inspect {rel}"
        )
        return

    proc = subprocess.run(
        [
            ffprobe_bin,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-show_entries",
            "stream=codec_type,codec_name,duration",
            "-of",
            "json",
            str(video_path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        err = proc.stderr.strip() or "unknown ffprobe error"
        violations.append(f"Gate ⑧ ({lesson}): ffprobe failed on {rel}: {err}")
        return

    try:
        probe_data = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        violations.append(
            f"Gate ⑧ ({lesson}): Invalid JSON from ffprobe on {rel}: {exc}"
        )
        return

    streams = probe_data.get("streams") or []
    video_streams = [s for s in streams if s.get("codec_type") == "video"]
    audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
    aac_streams = [
        s for s in audio_streams if (s.get("codec_name") or "").lower() == "aac"
    ]

    if not video_streams:
        violations.append(f"Gate ⑧ ({lesson}): No video stream found in {rel}")
    if not audio_streams:
        violations.append(
            f"Gate ⑧ ({lesson}): No audio stream found in {rel} (-an stripped videos are forbidden)"
        )
    elif not aac_streams:
        found_codecs = ", ".join(
            sorted({str(s.get("codec_name")) for s in audio_streams})
        )
        violations.append(
            f"Gate ⑧ ({lesson}): Expected 'aac' audio stream in {rel}, found: {found_codecs}"
        )

    raw_duration = (probe_data.get("format") or {}).get("duration")
    duration: Optional[float] = None
    if raw_duration is not None:
        try:
            duration = float(raw_duration)
        except (TypeError, ValueError):
            duration = None
    if duration is None:
        for s in video_streams:
            if s.get("duration") is not None:
                try:
                    duration = float(s["duration"])
                    break
                except (TypeError, ValueError):
                    pass

    if duration is None:
        violations.append(
            f"Gate ⑧ ({lesson}): Unable to determine video duration for {rel}"
        )
    elif duration < min_duration:
        violations.append(
            f"Gate ⑧ ({lesson}): {rel} duration is {duration:.2f}s < {min_duration:.2f}s "
            f"(1-turn 8-10s shortcuts are forbidden)"
        )
    elif duration > 22.5:
        violations.append(
            f"Gate ⑧ ({lesson}): {rel} duration is {duration:.2f}s > 22.50s "
            f"(expected 16.0-22.5s seamless 2-turn window)"
        )

    # Gate ⑧-QC: Mandatory 2fps visual audit contact sheet (>= 30,000 bytes)
    qc_sheet_path = repo_root / "assets" / "qc" / f"tabi_{l0x}_contact_sheet.jpg"
    qc_rel = f"assets/qc/tabi_{l0x}_contact_sheet.jpg"
    if not qc_sheet_path.is_file():
        violations.append(
            f"Gate ⑧-QC ({lesson}): Missing mandatory 2fps contact sheet {qc_rel}"
        )
    else:
        qc_size = qc_sheet_path.stat().st_size
        if qc_size < 30000:
            violations.append(
                f"Gate ⑧-QC ({lesson}): 2fps contact sheet {qc_rel} is too small "
                f"({qc_size} bytes < 30000 bytes)"
            )


def check_gate_9(repo_root: Path, lesson: str, violations: List[str]) -> None:
    l0x = lesson.lower()
    html_name = f"tabi-{l0x}.html"
    html_path = repo_root / html_name
    if not html_path.is_file():
        violations.append(f"Gate ⑨ ({lesson}): Missing lesson web page {html_name}")
        return

    html_text = html_path.read_text(encoding="utf-8")

    # 1. Zero personal names (no meta-rule exemptions inside user-facing HTML)
    scan_personal_names(
        rel_path=html_name,
        text=html_text,
        violations=violations,
        gate_label=f"Gate ⑨ ({lesson})",
        allow_meta_rule_lines=False,
    )

    # 2. Zero raw cloud service URLs
    for lineno, line in enumerate(html_text.splitlines(), start=1):
        m = RAW_RUN_HOST_HTML_RE.search(line)
        if m:
            violations.append(
                f"Gate ⑨ ({lesson}): Forbidden raw cloud URL reference found in {html_name}:{lineno}"
            )

    # 3. Zero browser speechSynthesis
    for lineno, line in enumerate(html_text.splitlines(), start=1):
        m = SPEECH_SYNTHESIS_RE.search(line)
        if m:
            violations.append(
                f"Gate ⑨ ({lesson}): Forbidden browser Web Speech API '{m.group(0)}' "
                f"in {html_name}:{lineno}"
            )

    # 4. Zero separate staff TTS dubbing over muted video
    for lineno, line in enumerate(html_text.splitlines(), start=1):
        m = SEPARATE_STAFF_TTS_RE.search(line)
        if m:
            violations.append(
                f"Gate ⑨ ({lesson}): Separate staff TTS dubbing reference '{m.group(0)}' "
                f"forbidden in {html_name}:{lineno}"
            )

    expected_video_ref = f"assets/video/tabi_{l0x}_pov.mp4"
    if expected_video_ref not in html_text:
        violations.append(
            f"Gate ⑨ ({lesson}): {html_name} does not reference native POV video '{expected_video_ref}'"
        )

    has_video_mute_attr_or_prop = bool(
        re.search(
            r"\.muted\s*=\s*true\b|<video\b[^>]*\bmuted\b|setAttribute\(\s*['\"]muted['\"]",
            html_text,
        )
    )
    has_video_unmute = bool(
        re.search(
            r"\.muted\s*=\s*false\b|removeAttribute\(\s*['\"]muted['\"]\s*\)",
            html_text,
        )
    )
    if has_video_mute_attr_or_prop and not has_video_unmute:
        violations.append(
            f"Gate ⑨ ({lesson}): {html_name} mutes POV video without unmuting native video audio during playback"
        )

    # 5. Adaptive response controls: 入門 / 初級 / 実践 (8 / 5 / 3s)
    missing_levels = [lvl for lvl in ("入門", "初級", "実践") if lvl not in html_text]
    if missing_levels:
        violations.append(
            f"Gate ⑨ ({lesson}): {html_name} missing adaptive response level control(s): "
            f"{', '.join(missing_levels)}"
        )

    missing_durations: List[str] = []
    for sec in ("8", "5", "3"):
        ms = str(int(sec) * 1000)
        if not re.search(
            rf"(?:(?<!\d){sec}(?:\.0)?\s*s\b|(?<!\d){sec}秒|\b{ms}\b|['\"]{sec}['\"])",
            html_text,
        ):
            missing_durations.append(f"{sec}s")
    if missing_durations:
        violations.append(
            f"Gate ⑨ ({lesson}): {html_name} missing adaptive response timing(s) (8/5/3s): "
            f"{', '.join(missing_durations)}"
        )

    # 6. Gate ⑨-SUB: Subtitle ON / OFF (実践) toggle + live #povCaptionBar overlay
    has_sub_mode_on = bool(
        re.search(r"data-sub-mode\s*=\s*['\"]on['\"]", html_text)
    )
    has_sub_mode_off = bool(
        re.search(r"data-sub-mode\s*=\s*['\"]off['\"]", html_text)
    )
    if not (has_sub_mode_on and has_sub_mode_off):
        violations.append(
            f"Gate ⑨-SUB ({lesson}): {html_name} missing data-sub-mode=\"on\" / data-sub-mode=\"off\" buttons"
        )
    for required_sub_label in ("字幕 ON", "字幕 OFF"):
        if required_sub_label not in html_text:
            violations.append(
                f"Gate ⑨-SUB ({lesson}): {html_name} missing '{required_sub_label}' toggle label"
            )
    if (
        not re.search(r"id\s*=\s*['\"]povCaptionBar['\"]", html_text)
        or "#povCaptionBar" not in html_text
    ):
        violations.append(
            f"Gate ⑨-SUB ({lesson}): {html_name} missing live caption overlay #povCaptionBar"
        )
    if not re.search(r"<body\b[^>]*\bdata-subtitles\s*=\s*['\"]on['\"]", html_text):
        violations.append(
            f"Gate ⑨-SUB ({lesson}): {html_name} <body> missing data-subtitles=\"on\" default attribute"
        )


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Validate TABI+ 9-Step Master Deliverables & SOP hard gates (①-⑨)."
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=default_root,
        help="Path to the repository root (default: parent of scripts/).",
    )
    parser.add_argument(
        "--check-upstream",
        action="store_true",
        help="Validate upstream SOP Gates ① and ②.",
    )
    parser.add_argument(
        "--lesson",
        type=str,
        default=None,
        help="Validate lesson-specific SOP Gates ④, ⑦, ⑧, ⑨ (plus upstream ①-②) for L01-L08.",
    )
    parser.add_argument(
        "--min-duration",
        type=float,
        default=15.5,
        help="Minimum required POV MP4 duration in seconds for Gate ⑧ (default: 15.5).",
    )
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv)
    repo_root = args.repo_root.resolve()

    violations: List[str] = []

    if not repo_root.is_dir():
        print(f"[FAIL] Repository root does not exist: {repo_root}", file=sys.stderr)
        print("SOP GATE FAILED: 1 violation.")
        return 1

    # Always enforce upstream Gates ① & ② (whether --check-upstream, --lesson, or default)
    check_gate_1(repo_root, violations)
    check_gate_2(repo_root, violations)

    if args.lesson is not None:
        lesson = args.lesson.strip().upper()
        if lesson not in LESSONS:
            violations.append(
                f"CLI: Invalid --lesson '{args.lesson}' (expected one of {', '.join(LESSONS)})"
            )
        else:
            check_gate_4(repo_root, lesson, violations)
            check_gate_7(repo_root, lesson, violations)
            check_gate_8(repo_root, lesson, args.min_duration, violations)
            check_gate_9(repo_root, lesson, violations)

    if violations:
        for v in violations:
            print(f"[FAIL] {v}")
        count = len(violations)
        noun = "violation" if count == 1 else "violations"
        print(f"SOP GATE FAILED: {count} {noun}.")
        return 1

    print("SOP GATE PASSED: 0 violations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
