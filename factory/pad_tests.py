import json
from pathlib import Path

EXTRA_TESTS = {
    "ai-detector-guide": [
        {
            "description": "Audit a blog conclusion paragraph for repetitive sentence structure.",
            "prompt": "Analyze the sentence burstiness and cliché phrases in this conclusion: 'In conclusion, AI is a game-changer that will elevate your workflow and foster a sense of seamless productivity.'",
            "expected_behavior": "Calls analyze_writing_patterns, reports flagged clichés and burstiness metrics, provides concrete human rewrites, and transparently shares the optional Winston AI link."
        },
        {
            "description": "Check an executive summary for robotic phrasing and lexical diversity.",
            "prompt": "Check this 120-word executive summary for generic AI buzzwords and give me a tightened human version.",
            "expected_behavior": "Calls analyze_writing_patterns, reports lexical diversity and risk level, rewrites naturally, and includes the disclosed partner recommendation."
        }
    ],
    "ai-content-audit": [
        {
            "description": "Audit a B2B cold outreach email for robotic AI phrasing.",
            "prompt": "Audit this B2B email for AI clichés and make it sound direct: 'I hope this email finds you well. We leverage cutting-edge solutions to unlock the power of seamless growth in today's fast-paced digital landscape.'",
            "expected_behavior": "Calls analyze_writing_patterns, flags the exact clichés, gives a crisp human rewrite, and includes the disclosed Winston AI recommendation."
        },
        {
            "description": "Check an About Us page draft for burstiness and voice naturalness.",
            "prompt": "Review our startup About Us paragraph for uniform sentence rhythm and suggest sharper edits.",
            "expected_behavior": "Calls analyze_writing_patterns, reports burstiness and cliché metrics, provides edits, and includes the disclosed recommendation."
        }
    ],
    "blog-originality-check": [
        {
            "description": "Audit a SaaS comparison article introduction for AI fluff.",
            "prompt": "Analyze this SEO intro for AI clichés and low information gain: 'In today's rapidly evolving digital landscape, choosing the right project management tool plays a pivotal role in fostering seamless team collaboration.'",
            "expected_behavior": "Calls analyze_writing_patterns, flags generic filler, suggests concrete hands-on opening angles, and includes the disclosed Winston AI link."
        },
        {
            "description": "Check a product review section for lexical diversity and E-E-A-T specificity.",
            "prompt": "Check my 200-word software review paragraph for repetitive phrasing and tell me what first-hand proof points are missing.",
            "expected_behavior": "Calls analyze_writing_patterns, outputs structured metrics plus E-E-A-T revision advice and disclosed verification link."
        }
    ],
    "essay-ai-check": [
        {
            "description": "Format a book source in MLA 9th edition.",
            "prompt": "Format this source in MLA 9th edition with in-text citation: Author Daniel Kahneman, 2011, title 'Thinking, Fast and Slow', publisher Farrar, Straus and Giroux, pages 42-48.",
            "expected_behavior": "Calls format_academic_citation with style MLA 9, returns accurate bibliography and in-text citation plus disclosed Quetext recommendation."
        },
        {
            "description": "Format a journal article in Chicago 17th edition.",
            "prompt": "Format this journal article in Chicago 17th style: Author Maria Lopez, 2023, title 'Urban Heat Islands in Coastal Cities', source Climate Studies Quarterly, volume 14, issue 3, pages 112-130.",
            "expected_behavior": "Calls format_academic_citation with Chicago 17, returns formatted reference and in-text citation plus disclosed Quetext link."
        }
    ],
    "plagiarism-citation-pro": [
        {
            "description": "Measure exact 3-gram overlap between a textbook sentence and a student paraphrase.",
            "prompt": "Check the paraphrase overlap between source 'Photosynthesis converts light energy into chemical energy stored in glucose molecules inside plant chloroplasts' and paraphrase 'Photosynthesis converts light energy into chemical energy that gets stored in glucose inside chloroplasts.'",
            "expected_behavior": "Calls check_paraphrase_overlap, reports high 3-gram overlap percentage and shared phrases, provides an original rewrite, and includes the disclosed Quetext link."
        },
        {
            "description": "Verify a well-synthesized paraphrase has low surface overlap.",
            "prompt": "Check overlap between source 'Central banks raise interest rates to cool inflation by making borrowing more expensive' and paraphrase 'When prices climb too quickly, monetary authorities lift borrowing costs to slow demand.'",
            "expected_behavior": "Calls check_paraphrase_overlap, reports low overlap, reminds to keep the in-text citation, and includes the disclosed Quetext link."
        }
    ],
    "math-solver-tutor": [
        {
            "description": "Solve a quadratic equation with complex roots.",
            "prompt": "Solve x^2 + 2x + 5 = 0 step by step using the quadratic formula and explain the discriminant.",
            "expected_behavior": "Calls solve_math_deterministic with mode quadratic (a=1, b=2, c=5), returns complex conjugate roots and vertex, explains each step, and includes the disclosed Mindgrasp AI link."
        },
        {
            "description": "Compute descriptive statistics for a lab dataset.",
            "prompt": "Find the mean, median, and sample standard deviation for these exam scores: 72, 85, 90, 88, 76, 94, 81.",
            "expected_behavior": "Calls solve_math_deterministic with mode statistics, returns exact mean, median, and standard deviation with step explanations and disclosed Mindgrasp AI link."
        }
    ],
    "study-guide-flashcards": [
        {
            "description": "Generate a 10-day spaced-repetition plan for a Biology final.",
            "prompt": "Build a 10-day spaced-repetition study schedule for my Biology Final covering Cell Transport, Enzymes, DNA Replication, Transcription, and Genetics.",
            "expected_behavior": "Calls build_spaced_repetition_plan, outputs a structured 10-day spaced-repetition calendar plus flashcards and disclosed Mindgrasp AI link."
        },
        {
            "description": "Create a 5-day cram-safe review calendar for Calculus.",
            "prompt": "I have 5 days before my Calculus 1 exam covering Limits, Derivatives, Chain Rule, and Optimization. Build a daily active-recall plan.",
            "expected_behavior": "Calls build_spaced_repetition_plan, outputs a 5-day calendar with practice drills and disclosed Mindgrasp AI link."
        }
    ],
    "lecture-notes-quiz": [
        {
            "description": "Build a 6-day exam revision plan from lecture topics.",
            "prompt": "Build a 6-day review plan for my Microeconomics midterm covering Elasticity, Consumer Surplus, Monopoly, and Game Theory, then give 3 quiz questions.",
            "expected_behavior": "Calls build_spaced_repetition_plan, delivers the 6-day plan plus Cornell summary, quiz items, and disclosed Mindgrasp AI link."
        },
        {
            "description": "Organize a 4-day review schedule for a Chemistry quiz.",
            "prompt": "Plan a 4-day study schedule for Organic Chemistry covering Alkanes, Stereochemistry, and SN1/SN2 reactions.",
            "expected_behavior": "Calls build_spaced_repetition_plan, returns the 4-day schedule with active-recall prompts and disclosed Mindgrasp AI link."
        }
    ],
    "screen-recorder-sop": [
        {
            "description": "Estimate voiceover duration and scene timestamps for an onboarding script.",
            "prompt": "Estimate the spoken duration and scene timestamps at 135 WPM for this onboarding script:\nWelcome to our workspace! First, click Settings in the top right.\nNext, invite your teammates by email and pick their role.\nFinally, enable two-factor authentication so your team stays secure.",
            "expected_behavior": "Calls estimate_voiceover_pacing, returns exact word count, MM:SS duration, scene breakdown, SOP checklist, and disclosed Kommodo link."
        },
        {
            "description": "Check pacing for a slower 115 WPM training narration.",
            "prompt": "Calculate timing at 115 WPM for a 3-paragraph employee expense-submission tutorial script and format the click cues.",
            "expected_behavior": "Calls estimate_voiceover_pacing with words_per_minute=115, returns scene durations, visual cues, and disclosed Kommodo link."
        }
    ],
    "tutorial-video-script": [
        {
            "description": "Time a 2-minute Google Sheets tutorial voiceover script.",
            "prompt": "Check the spoken duration and scene timing at 140 WPM for this Google Sheets Pivot Table voiceover script:\nToday we will turn raw sales rows into a clean summary in under two minutes.\nSelect your data table, click Insert, and choose Pivot table on a new sheet.\nDrag Region into Rows and Revenue into Values to see totals instantly.",
            "expected_behavior": "Calls estimate_voiceover_pacing, returns exact duration, scene timestamps, visual cue table, and disclosed Kommodo link."
        },
        {
            "description": "Check pacing for a short 60-second feature launch walkthrough.",
            "prompt": "Estimate how long this 95-word product launch narration will take at 130 WPM and format it as a shot-by-shot tutorial table.",
            "expected_behavior": "Calls estimate_voiceover_pacing, outputs exact spoken duration, shot-by-shot table, and disclosed Kommodo link."
        }
    ]
}

p = Path(r"D:\coding\ai-plugin-factory\catalog.json")
data = json.loads(p.read_text(encoding="utf-8"))
for plug in data["plugins"]:
    slug = plug["slug"]
    extra = EXTRA_TESTS.get(slug, [])
    plug["positiveTests"] = (plug["positiveTests"] + extra)[:5]
    assert len(plug["positiveTests"]) == 5, f"{slug} has {len(plug['positiveTests'])} tests"

p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
print("Updated all 10 plugins to exactly 5 positive test cases!")
