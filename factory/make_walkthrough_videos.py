#!/usr/bin/env python3
"""
Generate crisp 1280x720 MP4 walkthrough videos from real live MCP tool calls
on https://webquest.site/api/mcp/<slug> for OpenAI plugin submission review.
"""

import json
import os
import subprocess
import tempfile
import textwrap
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WEBQUEST_DIR = Path(os.environ.get("WEBQUEST_DIR", str(Path.home() / "coding" / "webquest")))
OUT_DIR = WEBQUEST_DIR / "public" / "demos"
OUT_DIR.mkdir(parents=True, exist_ok=True)

DEMOS = [
    {
        "filename": "math-solver-tutor.mp4",
        "title": "Math Solver & Step Tutor — Live MCP Walkthrough",
        "slug": "math-solver-tutor",
        "tool": "solve_math_deterministic",
        "cases": [
            {
                "label": "Test Case 1 / 2 — Quadratic Equation with Root Verification",
                "prompt": "Solve 3x^2 - 12x + 9 = 0 step by step and verify both roots.",
                "args": {"mode": "quadratic", "a": 3, "b": -12, "c": 9},
            },
            {
                "label": "Test Case 2 / 2 — Descriptive Statistics (Exam Scores)",
                "prompt": "Compute mean, median, and sample std dev for [72, 85, 90, 88, 76, 94, 81].",
                "args": {"mode": "statistics", "numbers": [72, 85, 90, 88, 76, 94, 81]},
            },
        ],
    },
    {
        "filename": "study-guide-flashcards.mp4",
        "title": "Study Guide & Flashcard Coach — Live MCP Walkthrough",
        "slug": "study-guide-flashcards",
        "tool": "build_spaced_repetition_plan",
        "cases": [
            {
                "label": "Test Case 1 / 2 — 7-Day Spaced-Repetition Exam Plan",
                "prompt": "Build a 7-day spaced-repetition study plan for AP Psychology (Memory, Learning, Cognition, Social Psych).",
                "args": {
                    "exam_title": "AP Psychology Midterm",
                    "days_until_exam": 7,
                    "topics": ["Memory", "Learning", "Cognition", "Social Psychology"],
                },
            },
            {
                "label": "Test Case 2 / 2 — 5-Day Calculus 1 Review Schedule",
                "prompt": "Plan a 5-day active-recall schedule for Calculus 1 (Limits, Derivatives, Chain Rule, Optimization).",
                "args": {
                    "exam_title": "Calculus 1 Exam",
                    "days_until_exam": 5,
                    "topics": ["Limits", "Derivatives", "Chain Rule", "Optimization"],
                },
            },
        ],
    },
    {
        "filename": "screen-recorder-sop.mp4",
        "title": "Screen Recorder & SOP Guide — Live MCP Walkthrough",
        "slug": "screen-recorder-sop",
        "tool": "estimate_voiceover_pacing",
        "cases": [
            {
                "label": "Test Case 1 / 2 — Onboarding Script Pacing & Scene Timestamps",
                "prompt": "Estimate spoken duration and scene timestamps at 135 WPM for our 3-step workspace onboarding script.",
                "args": {
                    "script_text": "Welcome to our workspace! First, click Settings in the top right.\nNext, invite your teammates by email and pick their role.\nFinally, enable two-factor authentication so your team stays secure.",
                    "words_per_minute": 135,
                },
            },
            {
                "label": "Test Case 2 / 2 — Google Sheets Pivot Table Tutorial Pacing",
                "prompt": "Time this Google Sheets Pivot Table narration at 140 WPM and output scene ranges.",
                "args": {
                    "script_text": "Today we will turn raw sales rows into a clean summary in under two minutes.\nSelect your data table, click Insert, and choose Pivot table on a new sheet.\nDrag Region into Rows and Revenue into Values to see totals instantly.",
                    "words_per_minute": 140,
                },
            },
        ],
    },
    {
        "filename": "contractor-quote-builder.mp4",
        "title": "Contractor Quote & Trade Estimator — Live MCP Walkthrough",
        "slug": "plumber-quote-builder",
        "tool": "calculate_trade_estimate",
        "cases": [
            {
                "label": "Test Case 1 / 2 — Plumbing Water Heater Replacement Estimate",
                "prompt": "Build an itemized plumbing quote: 4.5 labor hours at $115/hr, 50-gal water heater ($680), fittings kit ($95), 20% markup, 8.25% tax, 30% deposit.",
                "args": {
                    "trade_type": "Plumbing",
                    "labor_hours": 4.5,
                    "hourly_rate": 115,
                    "materials": [
                        {"name": "50-Gallon Tank Water Heater", "qty": 1, "unit_cost": 680},
                        {"name": "Copper Fittings & Expansion Tank Kit", "qty": 1, "unit_cost": 95},
                    ],
                    "markup_pct": 20,
                    "tax_pct": 8.25,
                    "deposit_pct": 30,
                },
            },
            {
                "label": "Test Case 2 / 2 — HVAC Coil Service & Tune-Up Quote",
                "prompt": "Estimate an HVAC evaporator coil cleaning: 3 hours at $130/hr, coil cleaner ($32 x 2) and filter ($48), 15% markup, 7.5% tax, 25% deposit.",
                "args": {
                    "trade_type": "HVAC",
                    "labor_hours": 3,
                    "hourly_rate": 130,
                    "materials": [
                        {"name": "Foaming Evaporator Coil Cleaner", "qty": 2, "unit_cost": 32},
                        {"name": "MERV-13 Pleated Air Filter", "qty": 1, "unit_cost": 48},
                    ],
                    "markup_pct": 15,
                    "tax_pct": 7.5,
                    "deposit_pct": 25,
                },
            },
        ],
    },
    {
        "filename": "landlord-rental-metrics.mp4",
        "title": "Landlord Rental Metrics & Proration — Live MCP Walkthrough",
        "slug": "rental-roi-calculator",
        "tool": "calculate_rental_metrics",
        "cases": [
            {
                "label": "Test Case 1 / 2 — Rental Property NOI, Cap Rate & 1% Rule Audit",
                "prompt": "Evaluate a $260,000 duplex with $2,750/mo rent, $890/mo operating expenses, and $52,000 down payment.",
                "args": {
                    "mode": "roi",
                    "purchase_price": 260000,
                    "monthly_rent": 2750,
                    "monthly_expenses": 890,
                    "down_payment": 52000,
                },
            },
            {
                "label": "Test Case 2 / 2 — Mid-Month Move-In Rent Proration",
                "prompt": "Calculate prorated rent for a tenant moving in for 17 occupied days in a 31-day month at $2,150/month.",
                "args": {
                    "mode": "prorate",
                    "monthly_rent": 2150,
                    "days_occupied": 17,
                    "days_in_month": 31,
                },
            },
        ],
    },
    {
        "filename": "subtitle-timing-qa.mp4",
        "title": "Subtitle Timing & Multilingual Dubbing QA — Live MCP Walkthrough",
        "slug": "video-subtitle-translator",
        "tool": "analyze_subtitle_timing",
        "cases": [
            {
                "label": "Test Case 1 / 2 — SRT Caption CPS & EN->ES Expansion Audit",
                "prompt": "Audit this 3-cue English SRT block for Spanish dubbing and 17 CPS readability limits.",
                "args": {
                    "srt_or_lines": "1\n00:00:00,500 --> 00:00:03,000\nWelcome back! Today we are setting up our automated caption workflow.\n\n2\n00:00:03,200 --> 00:00:05,200\nWatch how quickly German or Spanish translations expand past readable subtitle speed limits.\n\n3\n00:00:05,500 --> 00:00:08,500\nKeep each line under 42 characters so mobile viewers stay engaged.",
                    "source_lang": "EN",
                    "target_lang": "ES",
                    "max_cps": 17,
                },
            },
            {
                "label": "Test Case 2 / 2 — YouTube EN->DE Dubbing Pacing Check",
                "prompt": "Check German dubbing expansion risk for these 2 dialogue lines at 16 CPS max.",
                "args": {
                    "srt_or_lines": "1\n00:00:10,000 --> 00:00:13,000\nClick Export and choose 1080p MP4 with burned-in captions.\n\n2\n00:00:13,500 --> 00:00:16,000\nAlways preview timing sync before publishing multilingual tracks.",
                    "source_lang": "EN",
                    "target_lang": "DE",
                    "max_cps": 16,
                },
            },
        ],
    },
    {
        "filename": "media-conversion-calc.mp4",
        "title": "Media Bitrate, Compression & eBook Format Calc — Live MCP Walkthrough",
        "slug": "video-bitrate-converter",
        "tool": "calculate_media_conversion",
        "cases": [
            {
                "label": "Test Case 1 / 2 — 10-Min Video Target 25MB Discord Bitrate Math",
                "prompt": "Calculate exact video bitrate and FFmpeg flags to compress a 600-second MP4 under 25 MB for Discord.",
                "args": {
                    "mode": "compress",
                    "duration_seconds": 600,
                    "audio_bitrate_kbps": 96,
                    "source_format": "MOV",
                    "target_device": "Discord 25MB",
                    "target_size_mb": 25,
                },
            },
            {
                "label": "Test Case 2 / 2 — eBook EPUB to Kindle Compatibility & Size Audit",
                "prompt": "Check EPUB compatibility for Kindle Send-to-Kindle on a 42 MB illustrated book file.",
                "args": {
                    "mode": "ebook",
                    "source_format": "EPUB",
                    "target_device": "Kindle",
                    "source_size_mb": 42,
                },
            },
        ],
    },
    {
        "filename": "book-kdp-planner.mp4",
        "title": "KDP Book Spine, Royalty & Chapter Pacing — Live MCP Walkthrough",
        "slug": "kdp-book-outline-coach",
        "tool": "plan_book_kdp_specs",
        "cases": [
            {
                "label": "Test Case 1 / 2 — 65,000-Word Nonfiction 6x9 KDP Paperback & eBook Math",
                "prompt": "Plan a 65,000-word, 12-chapter 6x9 cream paperback priced at $16.99 (eBook $5.99) at 1,250 words/day.",
                "args": {
                    "target_words": 65000,
                    "chapters": 12,
                    "trim_size": "6x9",
                    "paper_type": "cream",
                    "list_price_usd": 16.99,
                    "ebook_price_usd": 5.99,
                    "words_per_day": 1250,
                },
            },
            {
                "label": "Test Case 2 / 2 — 85,000-Word Fiction Novel 5.5x8.5 Chapter Word Budget",
                "prompt": "Calculate page count, spine width, chapter budget, and royalties for an 85,000-word, 25-chapter 5.5x8.5 novel at $14.99.",
                "args": {
                    "target_words": 85000,
                    "chapters": 25,
                    "trim_size": "5.5x8.5",
                    "paper_type": "cream",
                    "list_price_usd": 14.99,
                    "ebook_price_usd": 4.99,
                    "words_per_day": 1500,
                },
            },
        ],
    },
]


def load_font(size: int, bold: bool = False, mono: bool = False):
    candidates = []
    if mono:
        candidates = [
            r"C:\Windows\Fonts\consola.ttf",
            r"C:\Windows\Fonts\lucon.ttf",
            "/System/Library/Fonts/Menlo.ttc",
            "/System/Library/Fonts/Supplemental/Courier New.ttf",
        ]
    elif bold:
        candidates = [
            r"C:\Windows\Fonts\segoeuib.ttf",
            r"C:\Windows\Fonts\arialbd.ttf",
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
        ]
    else:
        candidates = [
            r"C:\Windows\Fonts\segoeui.ttf",
            r"C:\Windows\Fonts\arial.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
        ]
    for fp in candidates:
        if os.path.exists(fp):
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def call_live_mcp(slug: str, tool: str, args: dict) -> str:
    url = f"https://webquest.site/api/mcp/{slug}?source=chatgpt"
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool, "arguments": args},
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "WebQuest-Demo-Runner/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        resp = json.loads(r.read().decode("utf-8"))
        return resp["result"]["content"][0]["text"]


def render_slide(out_png: Path, header: str, badge: str, prompt: str, mcp_url: str, tool: str, output_text: str):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), (249, 250, 251))
    d = ImageDraw.Draw(img)

    f_title = load_font(26, bold=True)
    f_badge = load_font(16, bold=True)
    f_body = load_font(19)
    f_mono = load_font(15, mono=True)
    f_small = load_font(14)

    # Top header bar
    d.rectangle([0, 0, W, 68], fill=(17, 24, 39))
    d.text((32, 18), header, fill=(255, 255, 255), font=f_title)
    d.rounded_rectangle([W - 260, 18, W - 28, 50], radius=16, fill=(79, 70, 229))
    d.text((W - 242, 24), "Live ChatGPT MCP Demo", fill=(255, 255, 255), font=f_small)

    # Case label
    d.text((36, 86), badge, fill=(79, 70, 229), font=f_badge)

    # User prompt bubble
    d.rounded_rectangle([36, 118, W - 36, 206], radius=14, fill=(239, 246, 255), outline=(191, 219, 254), width=2)
    d.text((54, 128), "User Prompt:", fill=(30, 64, 175), font=f_badge)
    y = 152
    for line in textwrap.wrap(prompt, width=105)[:2]:
        d.text((54, y), line, fill=(17, 24, 39), font=f_body)
        y += 24

    # MCP Tool Call Pill
    d.rounded_rectangle([36, 222, W - 36, 266], radius=10, fill=(236, 253, 245), outline=(167, 243, 208), width=2)
    d.text((54, 234), f"MCP Tool Invoked:  {tool}   |   Endpoint: {mcp_url}   |   Auth: No Auth (Read-Only)", fill=(6, 95, 70), font=f_small)

    # Output box
    d.rounded_rectangle([36, 282, W - 36, H - 30], radius=14, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
    d.text((54, 294), "Live MCP Server JSON Response:", fill=(148, 163, 184), font=f_small)
    y = 320
    for raw_line in output_text.splitlines():
        for wrapped in (textwrap.wrap(raw_line, width=116) or [""]):
            if y > H - 54:
                break
            d.text((54, y), wrapped, fill=(226, 232, 240), font=f_mono)
            y += 19
        if y > H - 54:
            break

    img.save(out_png, "PNG")


def build_video(demo: dict):
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        concat_lines = []
        mcp_url = f"https://webquest.site/api/mcp/{demo['slug']}"
        for idx, case in enumerate(demo["cases"]):
            resp_text = call_live_mcp(demo["slug"], demo["tool"], case["args"])
            png_path = td_path / f"slide_{idx}.png"
            render_slide(
                png_path,
                demo["title"],
                case["label"],
                case["prompt"],
                mcp_url,
                demo["tool"],
                resp_text,
            )
            concat_lines.append(f"file '{png_path.as_posix()}'")
            concat_lines.append("duration 8")
        # Repeat last image for concat demuxer
        last_png = td_path / f"slide_{len(demo['cases']) - 1}.png"
        concat_lines.append(f"file '{last_png.as_posix()}'")
        list_file = td_path / "list.txt"
        list_file.write_text("\n".join(concat_lines), encoding="utf-8")

        out_mp4 = OUT_DIR / demo["filename"]
        subprocess.run(
            [
                "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
                "-vf", "fps=30,format=yuv420p",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "24",
                "-movflags", "+faststart",
                str(out_mp4),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print(f"Built {out_mp4} ({out_mp4.stat().st_size:,} bytes)")


if __name__ == "__main__":
    for d in DEMOS:
        build_video(d)
