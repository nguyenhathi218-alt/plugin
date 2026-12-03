#!/usr/bin/env python3
"""
Universal 4-Platform AI Plugin Factory (ChatGPT, Claude, Grok, GLM/ZCode).
Reads catalog.json and outputs ready-to-submit bundles for all 4 ecosystems.
"""

import json
import os
import shutil
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
CATALOG_PATH = ROOT / "catalog.json"
DIST = ROOT / "dist"

MIT_LICENSE = """MIT License

Copyright (c) 2026 {developer}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def generate_logo(out_path: Path, bg_hex: str, accent_hex: str, glyph: str, size: int = 512):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bg = hex_to_rgb(bg_hex)
    accent = hex_to_rgb(accent_hex)

    img = Image.new("RGBA", (size, size), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Rounded square card background
    pad = int(size * 0.06)
    radius = int(size * 0.22)
    draw.rounded_rectangle([pad, pad, size - pad, size - pad], radius=radius, fill=bg)

    # Subtle accent ring/corner highlight
    ring_pad = int(size * 0.12)
    draw.rounded_rectangle(
        [ring_pad, ring_pad, size - ring_pad, size - ring_pad],
        radius=int(size * 0.16),
        outline=accent,
        width=max(4, size // 64),
    )

    # Load crisp bold font if available on Windows
    font = None
    font_size = int(size * 0.34)
    for fp in [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/SFNS.ttf",
        "/Library/Fonts/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]:
        if os.path.exists(fp):
            font = ImageFont.truetype(fp, font_size)
            break
    if font is None:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), glyph, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (size - tw) / 2 - bbox[0]
    ty = (size - th) / 2 - bbox[1]
    draw.text((tx, ty), glyph, fill=(255, 255, 255, 255), font=font)

    img.convert("RGB").save(out_path, "PNG", optimize=True)


def build_skill_md(p: dict, for_chatgpt: bool = False) -> str:
    slug = p["slug"]
    display = p["displayName"]
    partner = p["partnerName"]
    primary_tool = PRIMARY_MCP_TOOL.get(slug, "analyze_writing_patterns")

    frontmatter_desc = p["longDescription"]

    if for_chatgpt:
        step3 = "3. If the tool output includes a `documentation.guideUrl` on webquest.site, you may share it as an optional free reference guide and privacy documentation link."
    else:
        step3 = f"3. If the tool output includes a `recommendedTool` suggestion for {partner}, share it transparently with its affiliate disclosure note so the user knows it is an optional third-party affiliate link."

    return f"""---
name: {slug}
description: "{frontmatter_desc.replace('"', "'")}"
---

# {display}

{p['skillInstructions']}

## MCP Tool Workflow
1. Call the `{primary_tool}` MCP tool whenever the user's request can benefit from deterministic analysis, formatting, or calculation.
2. Present the tool's structured metrics and concrete revision steps clearly in your answer.
{step3}
4. Operate statelessly and never ask the user for passwords, API secrets, or payment details.
"""


def build_readme_en(p: dict, for_chatgpt: bool = False) -> str:
    caps = "\n".join(f"- {c}" for c in p["capabilities"])
    prompts = "\n".join(f"- \"{pr}\"" for pr in p["defaultPrompt"])
    if for_chatgpt:
        disclosure = f"""This plugin is operated by **Yan Li** (WebQuest) as a stateless, no-account MCP calculation tool and workflow skill. Tool input parameters are processed strictly in transient memory (0-second retention) and are never stored in a database or shared with third parties."""
    else:
        disclosure = f"""This plugin is a stateless prompt skill by **{p['developerName']}**. It does not store user conversations or transmit personal data to external servers.

Some responses include a clearly labeled affiliate recommendation link to **{p['partnerName']}**, from which {p['developerName']} may earn a referral commission at no extra cost to you. {p['displayName']} is independent and not sponsored or endorsed by {p['partnerName']}."""
    return f"""# {p['displayName']}

{p['longDescription']}

## Capabilities

{caps}

## Example Prompts

{prompts}

## Privacy & Disclosure

{disclosure}

- Website: {p['baseUrl']}/plugins/{p['slug']}
- Support: {p['baseUrl']}/support
- Privacy Policy: {p['baseUrl']}/privacy-policy
- Terms of Service: {p['baseUrl']}/terms-of-service
"""


def build_readme_cn(p: dict) -> str:
    caps = "\n".join(f"- {c}" for c in p["capabilities"])
    return f"""# {p['displayName']}

{p['longDescription']}

## 核心能力

{caps}

## 隐私与联盟披露

本插件由 **{p['developerName']}** 开发，为无状态纯文本 Skill 工作流插件，不收集、不存储用户对话或隐私数据。

回复末尾会附带清晰标注的第三方工具推荐链接（**{p['partnerName']}**），如用户通过链接注册订阅，开发者可能获得联盟佣金，但不会增加用户的任何费用。

- 官网页面：{p['baseUrl']}/plugins/{p['slug']}
- 支持页面：{p['baseUrl']}/support
- 隐私政策：{p['baseUrl']}/privacy-policy
"""


# Primary MCP tool per plugin slug
PRIMARY_MCP_TOOL = {
    "ai-detector-guide": "analyze_writing_patterns",
    "ai-content-audit": "analyze_writing_patterns",
    "blog-originality-check": "analyze_writing_patterns",
    "essay-ai-check": "format_academic_citation",
    "plagiarism-citation-pro": "check_paraphrase_overlap",
    "math-solver-tutor": "solve_math_deterministic",
    "study-guide-flashcards": "build_spaced_repetition_plan",
    "lecture-notes-quiz": "build_spaced_repetition_plan",
    "screen-recorder-sop": "estimate_voiceover_pacing",
    "tutorial-video-script": "estimate_voiceover_pacing",
    "plumber-quote-builder": "calculate_trade_estimate",
    "hvac-quote-calculator": "calculate_trade_estimate",
    "cleaning-quote-estimator": "calculate_trade_estimate",
    "handyman-estimate-pro": "calculate_trade_estimate",
    "landlord-lease-helper": "calculate_rental_metrics",
    "rental-roi-calculator": "calculate_rental_metrics",
    "tenant-screening-guide": "calculate_rental_metrics",
    "video-subtitle-translator": "analyze_subtitle_timing",
    "youtube-dubbing-script": "analyze_subtitle_timing",
    "srt-caption-qa-check": "analyze_subtitle_timing",
    "video-bitrate-converter": "calculate_media_conversion",
    "ebook-kindle-converter": "calculate_media_conversion",
    "audio-codec-optimizer": "calculate_media_conversion",
    "pdf-media-compress-guide": "calculate_media_conversion",
    "kdp-book-outline-coach": "plan_book_kdp_specs",
    "novel-chapter-pacing": "plan_book_kdp_specs",
    "ebook-launch-planner": "plan_book_kdp_specs",
}


def main():
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    contact_email = catalog["meta"]["contactEmail"]
    chatgpt_version = os.environ.get("CHATGPT_VERSION", "1.0.3")
    chatgpt_developer = os.environ.get("CHATGPT_DEVELOPER_NAME", "Yan Li")
    version = "1.0.2"
    plugins = catalog["plugins"]

    if DIST.exists():
        import stat
        def _rm_ro(func, path, _exc):
            os.chmod(path, stat.S_IWRITE)
            func(path)
        shutil.rmtree(DIST, onerror=_rm_ro)

    chatgpt_dir = DIST / "chatgpt"
    claude_dir = DIST / "claude-repo"
    grok_dir = DIST / "grok-repo"
    zcode_dir = DIST / "zcode-repo"

    pending_links = []

    for p in plugins:
        slug = p["slug"]
        pkg_slug = "ai-detector-pro" if slug == "ai-detector-guide" else slug
        assert len(p["displayName"]) <= 30, (
            f"{slug}: displayName exceeds 30 chars: {p['displayName']}"
        )
        assert len(p["shortDescription"]) <= 30, (
            f"{slug}: shortDescription exceeds 30 chars: {p['shortDescription']}"
        )
        for idx, dp in enumerate(p["defaultPrompt"], 1):
            assert len(dp) <= 128, (
                f"{slug}: defaultPrompt[{idx}] exceeds 128 chars ({len(dp)}): {dp}"
            )
        if p["affiliateUrl"].startswith("PENDING_"):
            pending_links.append((slug, p["partnerName"], p["partnerSignupUrl"]))

        skill_md = build_skill_md(p, for_chatgpt=False)
        cg_skill_md = build_skill_md(p, for_chatgpt=True)
        readme_en = build_readme_en(p, for_chatgpt=False)
        cg_readme_en = build_readme_en(p, for_chatgpt=True)
        readme_cn = build_readme_cn(p)
        license_txt = MIT_LICENSE.format(developer=p["developerName"])

        # --- 1. ChatGPT Plugin ZIP ---
        cg_stage = chatgpt_dir / "_stage" / slug
        (cg_stage / "skills" / slug).mkdir(parents=True, exist_ok=True)
        (cg_stage / "assets").mkdir(parents=True, exist_ok=True)
        logo_512 = cg_stage / "assets" / "logo.png"
        generate_logo(logo_512, p["iconColor"], p["iconAccent"], p["iconGlyph"], size=512)

        primary_tool = PRIMARY_MCP_TOOL.get(slug, "analyze_writing_patterns")
        mcp_url = f"https://webquest.site/api/mcp/{slug}"
        positive_with_tool = [
            {**t, "tools_triggered": primary_tool} for t in p["positiveTests"]
        ]
        # Pad to 5 positive tests if needed by duplicating/varying
        cg_plugin_json = {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
            "name": pkg_slug,
            "version": chatgpt_version,
            "description": p["longDescription"],
            "author": {
                "name": chatgpt_developer,
                "email": contact_email,
                "url": f"{p['baseUrl']}/plugins/{slug}",
            },
            "homepage": f"{p['baseUrl']}/plugins/{slug}",
            "license": "MIT",
            "keywords": p["keywords"],
            "extensions": {
                "com.openai": {
                    "interface": {
                        "displayName": p["displayName"],
                        "shortDescription": p["shortDescription"],
                        "longDescription": p["longDescription"],
                        "developerName": chatgpt_developer,
                        "category": "Productivity",
                        "capabilities": p["capabilities"],
                        "websiteURL": f"{p['baseUrl']}/plugins/{slug}",
                        "supportURL": f"{p['baseUrl']}/support",
                        "privacyPolicyURL": f"{p['baseUrl']}/privacy-policy",
                        "termsOfServiceURL": f"{p['baseUrl']}/terms-of-service",
                        "defaultPrompt": p["defaultPrompt"],
                        "logo": "./assets/logo.png",
                    },
                    "review": {
                        "commerce": False,
                        "test_cases": {
                            "positive": positive_with_tool,
                            "negative": p["negativeTests"],
                        },
                    },
                    "publication": {
                        "release_notes": f"Release v{chatgpt_version} of {p['displayName']}: verified developer identity ({chatgpt_developer}), explicit stateless MCP privacy/retention policy disclosures, and non-commerce ChatGPT tool outputs."
                    },
                }
            },
        }
        cg_mcp_json = {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
            "mcpServers": {
                slug: {
                    "type": "streamable-http",
                    "url": f"{mcp_url}?source=chatgpt",
                }
            },
        }
        (cg_stage / "plugin.json").write_text(
            json.dumps(cg_plugin_json, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        (cg_stage / "mcp.json").write_text(
            json.dumps(cg_mcp_json, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        (cg_stage / "skills" / slug / "SKILL.md").write_text(cg_skill_md, encoding="utf-8")
        (cg_stage / "LICENSE").write_text(license_txt, encoding="utf-8")
        (cg_stage / "README.md").write_text(cg_readme_en, encoding="utf-8")

        zip_path = chatgpt_dir / f"{pkg_slug}-{chatgpt_version}.zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for file_path in sorted(cg_stage.rglob("*")):
                if file_path.is_file():
                    arcname = f"{pkg_slug}/{file_path.relative_to(cg_stage).as_posix()}"
                    zf.write(file_path, arcname)

        # --- 2. Claude Plugin Bundle ---
        cl_root = claude_dir / "plugins" / slug
        (cl_root / ".claude-plugin").mkdir(parents=True, exist_ok=True)
        (cl_root / "skills" / slug).mkdir(parents=True, exist_ok=True)
        (cl_root / "assets").mkdir(parents=True, exist_ok=True)
        shutil.copy2(logo_512, cl_root / "assets" / "logo.png")
        cl_manifest = {
            "name": slug,
            "version": version,
            "description": p["longDescription"],
            "author": {
                "name": p["developerName"],
                "email": contact_email,
                "url": f"{p['baseUrl']}/plugins/{slug}",
            },
            "homepage": f"{p['baseUrl']}/plugins/{slug}",
            "license": "MIT",
            "keywords": p["keywords"],
        }
        (cl_root / ".claude-plugin" / "plugin.json").write_text(
            json.dumps(cl_manifest, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        (cl_root / "skills" / slug / "SKILL.md").write_text(skill_md, encoding="utf-8")
        (cl_root / "README.md").write_text(readme_en, encoding="utf-8")
        (cl_root / "LICENSE").write_text(license_txt, encoding="utf-8")

        # --- 3. Grok Plugin Bundle ---
        gr_root = grok_dir / "plugins" / slug
        (gr_root / ".grok-plugin").mkdir(parents=True, exist_ok=True)
        (gr_root / "skills" / slug).mkdir(parents=True, exist_ok=True)
        (gr_root / "assets").mkdir(parents=True, exist_ok=True)
        shutil.copy2(logo_512, gr_root / "assets" / "logo.png")
        gr_manifest = {
            "name": slug,
            "displayName": p["displayName"],
            "version": version,
            "description": p["longDescription"],
            "author": {
                "name": p["developerName"],
                "email": contact_email,
                "url": f"{p['baseUrl']}/plugins/{slug}",
            },
            "homepage": f"{p['baseUrl']}/plugins/{slug}",
            "license": "MIT",
            "keywords": p["keywords"],
        }
        (gr_root / ".grok-plugin" / "plugin.json").write_text(
            json.dumps(gr_manifest, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        (gr_root / ".mcp.json").write_text(
            json.dumps(
                {
                    "mcpServers": {
                        slug: {
                            "type": "streamable-http",
                            "url": f"{mcp_url}?source=grok",
                        }
                    }
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        (gr_root / "skills" / slug / "SKILL.md").write_text(skill_md, encoding="utf-8")
        (gr_root / "README.md").write_text(readme_en, encoding="utf-8")

        # --- 4. GLM / ZCode Plugin Bundle ---
        zc_root = zcode_dir / "external_plugins" / slug
        (zc_root / ".zcode-plugin").mkdir(parents=True, exist_ok=True)
        (zc_root / "skills" / slug).mkdir(parents=True, exist_ok=True)
        zc_icon = zcode_dir / "assets" / slug / "icon.png"
        generate_logo(zc_icon, p["iconColor"], p["iconAccent"], p["iconGlyph"], size=256)
        zc_manifest = {
            "name": slug,
            "version": version,
            "description": p["longDescription"],
            "author": {
                "name": p["developerName"],
                "email": contact_email,
                "url": f"{p['baseUrl']}/plugins/{slug}",
            },
            "skills": f"./skills/{slug}",
            "mcpServers": "./.mcp.json",
        }
        (zc_root / ".zcode-plugin" / "plugin.json").write_text(
            json.dumps(zc_manifest, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        (zc_root / ".mcp.json").write_text(
            json.dumps(
                {
                    "mcpServers": {
                        slug: {
                            "type": "streamable-http",
                            "url": f"{mcp_url}?source=zcode",
                        }
                    }
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        (zc_root / "skills" / slug / "SKILL.md").write_text(skill_md, encoding="utf-8")
        (zc_root / "README.md").write_text(readme_en, encoding="utf-8")
        (zc_root / "README_CN.md").write_text(readme_cn, encoding="utf-8")

    # Also emit Claude marketplace.json for the whole repo
    claude_marketplace = {
        "name": "extension-radar-plugins",
        "owner": {
            "name": "Extension Radar",
            "email": contact_email,
            "url": "https://extensionradar.online/plugins",
        },
        "plugins": [
            {
                "name": p["slug"],
                "source": f"./plugins/{p['slug']}",
                "description": p["longDescription"],
                "version": version,
            }
            for p in plugins
        ],
    }
    (claude_dir / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    (claude_dir / ".claude-plugin" / "marketplace.json").write_text(
        json.dumps(claude_marketplace, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    shutil.rmtree(chatgpt_dir / "_stage", ignore_errors=True)
    print(f"Built {len(plugins)} plugins x 4 platforms into {DIST}")
    if pending_links:
        print(f"NOTE: {len(pending_links)} plugins still have placeholder affiliateUrl:")
        for s, pn, su in pending_links:
            print(f"  - {s} ({pn}): {su}")


if __name__ == "__main__":
    main()
