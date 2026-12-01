# Mac Handoff Briefing: OpenAI Plugins (#6–#10) + Grok Marketplace

All backend MCP servers (`https://webquest.site/api/mcp/<slug>`), landing pages, privacy/terms/support pages, domain verification (`webquest.site` is already permanently verified in OpenAI Org `Nguyen`), and demo walkthrough MP4s (`https://webquest.site/demos/*.mp4`) are **already live (`200 OK`)**.

## Already Completed on OpenAI (Do NOT re-upload)
1. `ai-content-audit` (`AI Content Check & Human Audit`) — `Version 1.0.2 · In review` | `MCP: Configured`
2. `ai-detector-pro` (`AI Detector & Plagiarism Guide`) — `Version 1.0.2 · In review` | `MCP: Configured` *(ignore the old v1.0.0 Needs attention draft)*
3. `blog-originality-check` (`SEO Article AI & Quality Check`) — `Version 1.0.2 · In review` | `MCP: Configured`
4. `essay-ai-check` (`Essay AI Check & Citation Fix`) — `Version 1.0.2 · In review` | `MCP: Configured`
5. `plagiarism-citation-pro` (`Plagiarism Check & APA/MLA Fix`) — `Version 1.0.2 · In review` | `MCP: Configured`

---

## Task A: Finish Remaining 5 OpenAI Plugins (`https://platform.openai.com/plugins`, Org `Nguyen`)

Account email: `nguyenhathi218@gmail.com` (sign in once if prompted).

### #6 — ALREADY UPLOADED & MCP CONNECTED (just finish Supporting content + Submit!)
- **Plugin**: `Math Solver & Step Tutor` (`math-solver-tutor`)
- **Direct URL**: `https://platform.openai.com/plugins/manage/plugin_asdk_app_6b0e8641bd9881919fc71928654f2a30?tab=details&version=appsub_6b0e8641bdc88191a386db649800adf9`
- **Steps**:
  1. Confirm `MCP configuration` is green `Configured` (if still `Configuration incomplete`, open `MCPs` tab -> click `Rescan` and wait until `Configured`).
  2. Click `Add review information` -> `Supporting content` -> set `Video walkthrough URL` to:
     `https://webquest.site/demos/math-solver-tutor.mp4`
     -> click `Save details`.
  3. Click `Submit for review` -> check all 6 compliance boxes -> optional note:
     `Stateless read-only MCP tool solve_math_deterministic provides deterministic math verification and step-by-step tutoring with optional disclosed recommendation for Mindgrasp AI. Demo walkthrough video attached.`
     -> click `Submit` -> confirm `Version 1.0.2 · In review` + `Configured`.

### #7–#10 — Upload ZIP + Connect MCP + Save Demo URL + Submit
For each of the 4 ZIPs in `./zips/`:

| # | ZIP file | Demo walkthrough URL (`Supporting content`) | MCP Tool | Reviewer Note |
|---|---|---|---|---|
| #7 | `zips/study-guide-flashcards-1.0.2.zip` | `https://webquest.site/demos/study-guide-flashcards.mp4` | `build_spaced_repetition_plan` | Stateless read-only MCP tool `build_spaced_repetition_plan` generates spaced repetition schedules and study guides with optional disclosed recommendation for Mindgrasp AI. Demo video walkthrough attached. |
| #8 | `zips/lecture-notes-quiz-1.0.2.zip` | `https://webquest.site/demos/study-guide-flashcards.mp4` | `build_spaced_repetition_plan` | Stateless read-only MCP tool `build_spaced_repetition_plan` builds practice quizzes and spaced review schedules with optional disclosed recommendation for Mindgrasp AI. Demo video walkthrough attached. |
| #9 | `zips/screen-recorder-sop-1.0.2.zip` | `https://webquest.site/demos/screen-recorder-sop.mp4` | `estimate_voiceover_pacing` | Stateless read-only MCP tool `estimate_voiceover_pacing` computes voiceover timing and SOP pacing with optional disclosed recommendation for Kommodo. Demo video walkthrough attached. |
| #10 | `zips/tutorial-video-script-1.0.2.zip` | `https://webquest.site/demos/screen-recorder-sop.mp4` | `estimate_voiceover_pacing` | Stateless read-only MCP tool `estimate_voiceover_pacing` estimates script pacing and scene timings with optional disclosed recommendation for Kommodo. Demo video walkthrough attached. |

**Exact per-plugin steps on `https://platform.openai.com/plugins`**:
1. Click `Upload new or existing plugin` -> upload `./zips/<file>.zip`.
2. Open the new plugin's `MCPs` tab -> click `Connect` -> in drawer click `Connect` (domain `webquest.site` is already verified, `No authentication`) -> wait for `Refresh tools` -> click `Refresh tools` -> close drawer -> click `Rescan` -> wait until `MCP configuration` is `Configured`.
3. Switch to `Metadata & Skills` -> confirm `Skills` shows `Checks passed` -> click `Add review information` -> `Supporting content` -> enter the matching Demo walkthrough URL -> click `Save details`.
4. Click `Submit for review` -> check all 6 compliance checkboxes -> paste the Reviewer Note -> click `Submit` -> confirm `Version 1.0.2 · In review` + `Configured`.
*(Note: yellow "Metadata checks failed — You can still submit your plugin" banner is non-blocking.)*

---

## Task B: Submit to Grok Plugin Marketplace
- **Submission URL**: `https://x.ai/bot/marketplace/submit-a-plugin`
- **Public GitHub Repo (`main` branch, already pushed with all 10 Grok plugins)**:
  `https://github.com/nguyenhathi218-alt/plugin`
- **Developer / Contact Info**:
  - Developer Name: `WebQuest`
  - Contact Name: `Nguyen Ha Thi`
  - Contact Email: `nguyenhathi218@gmail.com`
  - Website: `https://webquest.site/plugins`
  - Support: `https://webquest.site/support`
  - Privacy Policy: `https://webquest.site/privacy-policy`
  - Terms of Service: `https://webquest.site/terms-of-service`
- Submit the repository / all 10 plugins under `plugins/<slug>` on `main` (if Grok requires login or human verification, pause and let the user complete login/verification).
