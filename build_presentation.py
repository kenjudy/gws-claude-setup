#!/usr/bin/env python3
"""
Populates the copied template presentation with AI-Generated Tech Debt content.
Run AFTER the initial duplication step (duplicate slides already created).
Presentation ID: 1XApBjGfCOhHNuypOwNgzX0OigqFXsId-pFzYIvHt4Wo
"""

import json, subprocess, sys

PRES_ID = "1XApBjGfCOhHNuypOwNgzX0OigqFXsId-pFzYIvHt4Wo"

# IDs from the duplication step
p3a = "SLIDES_API1866362809_0"
p3b = "SLIDES_API1866362809_12"
p3c = "SLIDES_API1866362809_24"
p3d = "SLIDES_API1866362809_36"
p3e = "SLIDES_API1866362809_48"
p4a = "SLIDES_API1866362809_60"
p4b = "SLIDES_API1866362809_73"
p4c = "SLIDES_API1866362809_86"
p4d = "SLIDES_API1866362809_99"
p4e = "SLIDES_API1866362809_112"
p4f = "SLIDES_API1866362809_125"
p5a = "SLIDES_API1866362809_138"
p5b = "SLIDES_API1866362809_156"
p7a = "SLIDES_API1866362809_174"
p7b = "SLIDES_API1866362809_204"

def gws_update(requests, label=""):
    payload = json.dumps({"requests": requests})
    result = subprocess.run(
        ['gws', 'slides', 'presentations', 'batchUpdate',
         '--params', f'{{"presentationId": "{PRES_ID}"}}',
         '--json', payload],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"ERROR [{label}]:", result.stderr[:500])
        sys.exit(1)
    print(f"OK [{label}]")
    return json.loads(result.stdout)

def gws_get():
    result = subprocess.run(
        ['gws', 'slides', 'presentations', 'get',
         '--params', f'{{"presentationId": "{PRES_ID}"}}'],
        capture_output=True, text=True
    )
    return json.loads(result.stdout)

# ── Step 1: Delete unused slides ──────────────────────────────────────────────
print("\n=== Step 1: Delete unused slides ===")
gws_update([
    {"deleteObject": {"objectId": "p6"}},
    {"deleteObject": {"objectId": "p11"}},
], "delete p6 p11")

# ── Step 2: Reorder slides ────────────────────────────────────────────────────
# Computed sequence of single-slide moves (each move uses insertion index
# based on the state BEFORE that move)
print("\n=== Step 2: Reorder slides ===")
# After delete, current order is:
# [p1,p2,p3,p3a,p3b,p3c,p3d,p3e,p4,p4a,p4b,p4c,p4d,p4e,p4f,p5,p5a,p5b,p7,p7a,p7b,p8,p9,p10,p12]
# Target:
# [p1,p2,p3,p7,p5,p8,p7a,p3a,p5a,p4,p3b,p9,p4a,p7b,p3c,p4b,p4c,p4d,p3d,p5b,p4e,p3e,p10,p4f,p12]

moves = [
    ("p7",  3),
    ("p5",  4),
    ("p8",  5),
    (p7a,   6),
    (p5a,   8),
    ("p4",  9),
    ("p9",  11),
    (p4a,   12),
    (p7b,   13),
    (p4b,   15),
    (p4c,   16),
    (p4d,   17),
    (p5b,   19),
    (p4e,   20),
    ("p10", 22),
]
for slide_id, idx in moves:
    gws_update([{"updateSlidesPosition": {
        "slideObjectIds": [slide_id],
        "insertionIndex": idx
    }}], f"move {slide_id[-6:]} → {idx}")

# ── Step 3: Verify slide order ────────────────────────────────────────────────
print("\n=== Step 3: Verify order ===")
pres = gws_get()
slides = pres["slides"]
print(f"Total slides: {len(slides)}")
for i, s in enumerate(slides):
    print(f"  {i+1}: {s['objectId']}")

# ── Step 4: Build text replacement helper ────────────────────────────────────
def get_elem_by_text(slide, search):
    """Find first element whose text contains search string."""
    for e in slide.get("pageElements", []):
        shape = e.get("shape", {})
        full = " ".join(
            te.get("textRun", {}).get("content", "")
            for te in shape.get("text", {}).get("textElements", [])
        )
        if search in full:
            return e["objectId"]
    return None

def get_all_text_elems(slide):
    """Return all {oid: text} for shapes with text in a slide."""
    result = {}
    for e in slide.get("pageElements", []):
        shape = e.get("shape", {})
        parts = [
            te.get("textRun", {}).get("content", "")
            for te in shape.get("text", {}).get("textElements", [])
        ]
        text = "".join(parts).strip()
        if text:
            result[e["objectId"]] = text
    return result

def rep(oid, text):
    if not oid:
        print(f"  WARNING: element not found for text: {repr(text[:40])}")
        return []
    return [
        {"deleteText": {"objectId": oid, "textRange": {"type": "ALL"}}},
        {"insertText": {"objectId": oid, "insertionIndex": 0, "text": text}},
    ]

# ── Step 5: Replace all slide content ────────────────────────────────────────
print("\n=== Step 5: Replacing content ===")

# Print element map for debugging
for i, s in enumerate(slides):
    print(f"\nSlide {i+1} ({s['objectId']}):")
    for oid, txt in get_all_text_elems(s).items():
        print(f"  {oid}: {repr(txt[:50])}")

all_req = []

# ── Slide 1: Title (p1) ──
s = slides[0]
all_req += rep(get_elem_by_text(s, "Presentation"), "AI-Generated Tech Debt\nApplying XP Disciplines to Close the\nAccountability Gap in AI-Assisted Development")
all_req += rep(get_elem_by_text(s, "Subtitle or session"), "XP 2026  ·  Industry & Practice  ·  São Paulo")
all_req += rep(get_elem_by_text(s, "Ken Judy"), "Ken Judy  ·  Senior Partner, Stride Consulting\nkenjudy.us  ·  stride.build")

# ── Slide 2: Agenda (p2) ──
s = slides[1]
# Topic items — find by number then topic text
all_req += rep(get_elem_by_text(s, "Topic One"),   "01\nThe Problem")
all_req += rep(get_elem_by_text(s, "Topic Two"),   "02\nWhy Review Fails")
all_req += rep(get_elem_by_text(s, "Topic Three"), "03\nThe Framework")
all_req += rep(get_elem_by_text(s, "Topic Four"),  "04\nLive Demo")
all_req += rep(get_elem_by_text(s, "Topic Five"),  "05\nMeasurement & Discussion")
all_req += rep(get_elem_by_text(s, "Replace this with a brief description"), "How XP disciplines close the accountability gap in AI-assisted development. Evidence, framework, live demo, and team discussion. 90 minutes.")

# ── Slide 3: Section 01 (p3) ──
s = slides[2]
all_req += rep(get_elem_by_text(s, "Section Title"), "The Problem")
all_req += rep(get_elem_by_text(s, "A brief description"), "The tools are working. The outcomes are not.")

# ── Slide 4: AI Adoption Stats (p7) ──
s = slides[3]
all_req += rep(get_elem_by_text(s, "Key Results"), "AI Coding Is Now Standard Practice")
all_req += rep(get_elem_by_text(s, "00%"),          "90%")
all_req += rep(get_elem_by_text(s, "Metric One"),   "use AI at work")
all_req += rep(get_elem_by_text(s, "00+"),          "80%+")
all_req += rep(get_elem_by_text(s, "Metric Two"),   "report productivity gains")
all_req += rep(get_elem_by_text(s, "$00M"),         "61%")
all_req += rep(get_elem_by_text(s, "Metric Three"), "never use agent mode")
all_req += rep(get_elem_by_text(s, "Bridge illustration"), "Chat and predictive text completion are where developers\nactually spend their time with AI. — DORA 2025")
# Replace 3 description elements (all say "Brief description")
brief_elems = [oid for oid, txt in get_all_text_elems(s).items() if "Brief description" in txt]
descs = ["DORA 2025", "DORA 2025", "DORA 2025"]
for oid, desc in zip(brief_elems, descs):
    all_req += rep(oid, desc)

# ── Slide 5: Two-Col Individual vs Team (p5) ──
s = slides[4]
all_req += rep(get_elem_by_text(s, "Two-Column Comparison"), "Individual Gains Do Not Equal Team Delivery")
all_req += rep(get_elem_by_text(s, "Left Column Heading"),  "Individual Gains")
all_req += rep(get_elem_by_text(s, "Right Column Heading"), "Team Delivery")
all_req += rep(get_elem_by_text(s, "First item in left"),
    "98% more PRs merged per developer\n80%+ report productivity gains\n59% report code quality improvements")
all_req += rep(get_elem_by_text(s, "First item in right"),
    "154% increase in pull request size\n91% increase in code review time\n9% increase in bug rates\n7.2% reduction in delivery stability")

# ── Slide 6: DORA Quote (p8) ──
s = slides[5]
all_req += rep(get_elem_by_text(s, "Replace this with a key insight"),
    '"The value of AI is not going to be unlocked by the technology itself, but by reimagining the system of work it inhabits."')
all_req += rep(get_elem_by_text(s, "Attribution"), "— DORA 2025")
all_req += rep(get_elem_by_text(s, "Brooklyn Bridge"), "")

# ── Slide 7: Code Quality Stats (p7a) ──
s = slides[6]
all_req += rep(get_elem_by_text(s, "Key Results"), "AI Adoption Is Degrading Code Quality")
all_req += rep(get_elem_by_text(s, "00%"),          "10x")
all_req += rep(get_elem_by_text(s, "Metric One"),   "increase in duplicated code blocks 2022–2024")
all_req += rep(get_elem_by_text(s, "00+"),          "17%")
all_req += rep(get_elem_by_text(s, "Metric Two"),   "of cloned code contains bugs")
all_req += rep(get_elem_by_text(s, "$00M"),         "18.42%")
all_req += rep(get_elem_by_text(s, "Metric Three"), "of those bugs propagate to copies")
all_req += rep(get_elem_by_text(s, "Bridge illustration"),
    '"Unstructured approach optimizes immediate output\nwhile undermining maintainability." — GitClear 2025')
brief_elems = [oid for oid, txt in get_all_text_elems(s).items() if "Brief description" in txt]
descs = ["GitClear 2025 — 211M lines of code", "Wagner et al.", "Mondal et al."]
for oid, desc in zip(brief_elems, descs):
    all_req += rep(oid, desc)

# ── Slide 8: Section 02 (p3a) ──
s = slides[7]
all_req += rep(get_elem_by_text(s, "Section Title"), "Why Review Fails")
all_req += rep(get_elem_by_text(s, "A brief description"), "The accountability gap and what research shows review is actually good at.")

# ── Slide 9: Two-Col Review (p5a) ──
s = slides[8]
all_req += rep(get_elem_by_text(s, "Two-Column Comparison"), "Code Review Was Never Good at Finding Bugs")
all_req += rep(get_elem_by_text(s, "Left Column Heading"),  "What Developers Expect Review to Do")
all_req += rep(get_elem_by_text(s, "Right Column Heading"), "What Review Actually Delivers")
all_req += rep(get_elem_by_text(s, "First item in left"),
    "Catch bugs\nVerify correctness\nFind security issues")
all_req += rep(get_elem_by_text(s, "First item in right"),
    "Understanding the code\nIdentifying alternative approaches\nEnforcing team standards\nKnowledge transfer")

# ── Slide 10: AI Volume Bullets (p4) ──
s = slides[9]
all_req += rep(get_elem_by_text(s, "Slide Title Here"), "AI Volume Makes This Worse at Every Level")
all_req += rep(get_elem_by_text(s, "Primary point"),
    "Volume\n91% increase in code review time. Reviewers accept larger chunks with less scrutiny.\n\nSpeed\nAI generates code faster than reviewers can absorb it. Review becomes perfunctory.\n\nConfidence\n30% of developers report little or no trust in AI output, yet commit it anyway.\n\nSignal Loss\ngit merge --squash destroys pre-merge signals. Main branch misses 10x the drift.")

# ── Slide 11: Section 03 (p3b) ──
s = slides[10]
all_req += rep(get_elem_by_text(s, "Section Title"), "The PDCA Framework")
all_req += rep(get_elem_by_text(s, "A brief description"), "Applying XP disciplines at the human-AI interaction level.")

# ── Slide 12: PDCA Diagram (p9) ──
s = slides[11]
all_req += rep(get_elem_by_text(s, "Plan-Do-Check-Act"), "The PDCA Cycle Applied to AI Coding")
all_req += rep(get_elem_by_text(s, "Define objective"),
    "Analyze codebase. Identify existing patterns and constraints. Produce implementation plan before writing any code. Developer reviews and approves before proceeding.")
all_req += rep(get_elem_by_text(s, "Execute with disciplined"),
    "Test-driven implementation in small, atomic increments. Working agreements enforce red-green discipline, block scope expansion, preserve git history.")
all_req += rep(get_elem_by_text(s, "Validate output"),
    "Completion analysis: agent reviews session transcript and generated code against original plan. Explicit definition of done beyond functional testing.")
all_req += rep(get_elem_by_text(s, "Reflect on learnings"),
    "Micro-retrospective. Agent analyzes what worked and suggests targeted refinements to prompts and interaction patterns for the next cycle.")

# ── Slide 13: Working Agreements (p4a) ──
s = slides[12]
all_req += rep(get_elem_by_text(s, "Slide Title Here"), "Working Agreements: Human Accountability in Writing")
all_req += rep(get_elem_by_text(s, "Primary point"),
    "Commitments made before the session begins. Not rules for the AI — rules for the developer.\n\n• I will not accept code the agent declares complete without running the Check phase\n• I will enforce test-first discipline: no production code without a failing test first\n• I will intervene when the agent crosses architectural boundaries or renames things for convenience\n• I will commit in small batches: one concern per commit, testable in isolation\n• I will retrospect after each session and refine my prompts based on what happened")

# ── Slide 14: Structure Stats (p7b) ──
s = slides[13]
all_req += rep(get_elem_by_text(s, "Key Results"), "Structure Works — the Research Is Clear")
all_req += rep(get_elem_by_text(s, "00%"),          "61%")
all_req += rep(get_elem_by_text(s, "Metric One"),   "defect reduction from PDCA in software dev")
all_req += rep(get_elem_by_text(s, "00+"),          "1–74%")
all_req += rep(get_elem_by_text(s, "Metric Two"),   "structured prompting vs. ad-hoc approaches")
all_req += rep(get_elem_by_text(s, "$00M"),         "80%")
all_req += rep(get_elem_by_text(s, "Metric Three"), "of unstructured sessions spent on debugging")
all_req += rep(get_elem_by_text(s, "Bridge illustration"),
    "DORA 2025: working in small batches positively moderates AI's impact on product performance.")
brief_elems = [oid for oid, txt in get_all_text_elems(s).items() if "Brief description" in txt]
descs = ["Ning et al., 2010", "Sahoo et al., 2024", "Author, 2025"]
for oid, desc in zip(brief_elems, descs):
    all_req += rep(oid, desc)

# ── Slide 15: Section 04 (p3c) ──
s = slides[14]
all_req += rep(get_elem_by_text(s, "Section Title"), "Live Demo")
all_req += rep(get_elem_by_text(s, "A brief description"), "PDCA-structured implementation with explicit human interventions.")

# ── Slide 16: Watch For (p4b) ──
s = slides[15]
all_req += rep(get_elem_by_text(s, "Slide Title Here"), "What to Watch For During the Demo")
all_req += rep(get_elem_by_text(s, "Primary point"),
    "Plan Phase: How much context the agent is given before writing any code. Watch the analysis output.\n\nIntervention: When and why the human steps in. Name the intervention type as it happens.\n\nRed-Green: Every production change preceded by a failing test. No exceptions.\n\nCheck Output: What the completion analysis surfaces that the agent got wrong or incomplete.\n\nAct Phase: What the retrospective recommends changing for the next session.")

# ── Slide 17: Interventions (p4c) ──
s = slides[16]
all_req += rep(get_elem_by_text(s, "Slide Title Here"), "Five Human Intervention Categories")
all_req += rep(get_elem_by_text(s, "Primary point"),
    "Architectural Discipline: Enforce separation of refactoring from feature work. Validate before proceeding.\n\nNaming Discipline: Name things for what they ARE, not what they were. Namespace and identifier hygiene.\n\nHistory Preservation: git mv not mv. Refactoring must preserve git blame and evolutionary history.\n\nBlast Radius Control: Block modification of shared utilities used by unrelated tests.\n\nDomain Semantics: Maintain domain correctness over test convenience. ILogger is a class and relationship.")

# ── Slide 18: Follow Along (p4d) ──
s = slides[17]
all_req += rep(get_elem_by_text(s, "Slide Title Here"), "Follow Along")
all_req += rep(get_elem_by_text(s, "Primary point"),
    "The framework's prompt templates are publicly available. Participants may install them during the session or in advance.\n\nPDCA Framework Prompts\ngithub.com/kenjudy/pdca-code-generation-process\n\nInfoQ Article\ninfoq.com/articles/PDCA-AI-code-generation\n\nGitHub Actions / Metrics\ngithub.com/stride-nyc/code-quality-metrics")

# ── Slide 19: Section 05 (p3d) ──
s = slides[18]
all_req += rep(get_elem_by_text(s, "Section Title"), "Measurement")
all_req += rep(get_elem_by_text(s, "A brief description"), "Knowing if it's working before the debt compounds.")

# ── Slide 20: Two-Col Measurement (p5b) ──
s = slides[19]
all_req += rep(get_elem_by_text(s, "Two-Column Comparison"), "Standard Measurement Misses the Problem")
all_req += rep(get_elem_by_text(s, "Left Column Heading"),  "Main Branch Analysis")
all_req += rep(get_elem_by_text(s, "Right Column Heading"), "Feature Branch Analysis")
all_req += rep(get_elem_by_text(s, "First item in left"),
    "git merge --squash collapses entire feature branches into one commit.\n\nGranular signals destroyed:\n  Large individual commits\n  Commit-by-commit test discipline\n  Additions-to-deletions ratios\n\nResult: sanitized view that hides how the code was actually written.")
all_req += rep(get_elem_by_text(s, "First item in right"),
    "Capture signals before squash-merge.\n\nSignals available:\n  Commit size distribution (p50/p90)\n  Sprawl (files per commit)\n  Test discipline rate\n  Velocity trend\n  Message quality\n\nReveals 10x higher drift rates than post-merge analysis.")

# ── Slide 21: Commit Signals (p4e) ──
s = slides[20]
all_req += rep(get_elem_by_text(s, "Slide Title Here"), "Five Commit-Level Signals for AI Drift")
all_req += rep(get_elem_by_text(s, "Primary point"),
    "Large Commit % (target < 20%)\nCommits > 100 lines. Proxy for wholesale AI code acceptance.\n\nSprawling Commit % (target < 10%)\nCommits touching > 5 files. Proxy for AI-suggested shotgun fixes.\n\nTest-First Discipline (target > 50%)\nCommits modifying both test and production files.\n\nCommit Size Distribution (p90 target < 200)\nDistributions reveal patterns averages conceal.\n\nVelocity Trend (target: Stable)\nGrowing commit size + accelerating velocity = volume without discipline.")

# ── Slide 22: Section 06 (p3e) ──
s = slides[21]
all_req += rep(get_elem_by_text(s, "Section Title"), "Discussion")
all_req += rep(get_elem_by_text(s, "A brief description"), "Your team. Your archetype. Your intervention priority.")

# ── Slide 23: Three-Col Archetypes (p10) ──
s = slides[22]
all_req += rep(get_elem_by_text(s, "Key Themes"), "Which Archetype Describes Your Team?")
all_req += rep(get_elem_by_text(s, "AI Adoption"),
    "Foundational Challenges")
all_req += rep(get_elem_by_text(s, "Moving teams from experimentation"),
    "Weak practices + AI = fastest debt accumulation. Large commits, low test discipline, erratic velocity. Intervention: enforce structure before scaling AI. (10% of teams)")
all_req += rep(get_elem_by_text(s, "Leadership Coaching"),
    "High Impact, Low Cadence")
all_req += rep(get_elem_by_text(s, "Mentoring technical leaders"),
    "Strong product results but high instability. Individual metrics look good. Delivery metrics do not. Risk: false confidence. Structural debt not yet visible. (7% of teams)")
all_req += rep(get_elem_by_text(s, "Legacy Modernization"),
    "Harmonious High-Achievers")
all_req += rep(get_elem_by_text(s, "Roslyn compiler"),
    "Strong practices + AI = compounding gains. Small batches, consistent test discipline, stable velocity. Measurement confirms and sustains what is already working. (<10% of teams)")

# ── Slide 24: Discussion Questions (p4f) ──
s = slides[23]
all_req += rep(get_elem_by_text(s, "Slide Title Here"), "Discussion: From Understanding to Action")
all_req += rep(get_elem_by_text(s, "Primary point"),
    "1. Looking at the five commit-level signals — which one would reveal the most about your team's current AI coding practice?\n\n2. Which of the five human intervention categories do you find yourself skipping most often in your own AI coding sessions?\n\n3. What is the first working agreement you would add to your own AI coding practice before your next session?")

# ── Slide 25: Closing (p12) ──
s = slides[24]
all_req += rep(get_elem_by_text(s, "Thank You"),
    "Human-centric agile disciplines are not constraints on AI capability.\nThey are a mechanism by which AI capability can be converted into delivery value.")
all_req += rep(get_elem_by_text(s, "Ken Judy"),
    "PDCA Framework:  github.com/kenjudy/pdca-code-generation-process  (CC License)\nGitHub Actions:  github.com/stride-nyc/code-quality-metrics\nInfoQ Article:   infoq.com/articles/PDCA-AI-code-generation\nAgile Alliance:  agilealliance.org/reducing-ai-code-debt\n\nContact:  ken@kenjudy.us  ·  kenjudy.us  ·  stride.build")
all_req += rep(get_elem_by_text(s, "Advancing People"), "kenjudy.us  ·  stride.build")
all_req += rep(get_elem_by_text(s, "Brooklyn Bridge"), "")

# ── Execute text replacements in batches ─────────────────────────────────────
print(f"\n=== Step 6: Applying {len(all_req)} text replacement requests ===")
BATCH = 50
for i in range(0, len(all_req), BATCH):
    batch = all_req[i:i+BATCH]
    gws_update(batch, f"text batch {i//BATCH + 1}")

print(f"\n✓ Done! Presentation: https://docs.google.com/presentation/d/{PRES_ID}/edit")
