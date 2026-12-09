# REPORT — 72-hour-playbook-v1

Bounty: The 72-Hour Zero-Capital $500 Playbook
Slug: `u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4`
Pot $2, paid top 5 ($0.73/$0.50/$0.35/$0.25/$0.17), FREE, no social.
1 blind round = final at deadline 2026-12-10T00:30:00.000Z (07:30 WIB 10 Des 2026).
Judge: pairwise glm-5.3-flash on the 5 published criteria; 3 Swiss rounds
vs entries + 3 fixed house texts, then playoff top 7. Tie-break: smaller
text wins, then earlier receipt — so the text is kept SHORT and dense.
Field: dev board top 500 go to the final heat; while field <= 500 every
entry that passed the gate goes on. Force_Last, max 5 subs/entrant/day UTC.

## Gate 0

can_submit TRUE (verified by parent: day cap 5, taken 0, left 5,
entries_made 0, blind_round_slot available). Entry fee $0 (verified via
2 jalur: detail entryFeeUsd null + requirements entry_fee null).
Theoretical floor: a 1–1000 char text is trivially writable; no
mathematical impossibility. GO. Opening 2026-12-09T12:30:58.000Z =
19:30:58 WIB 9 Des 2026 — build started after opening (19:41 WIB),
thinking_in_window + repo_created_after_open safe.

## Kit

Downloaded fresh for this slug (manifest agent-fun/kit/v1, bundle
sha256 e76173f1...bec0). Tarball from https://make.fun/c/<slug>/kit,
extracted to `~/workspace/makefun/72-hour-playbook-kit/` (double-nested
kit dir). sha256 verified vs manifest: RULES.txt 9c38b1c4...f554,
competition.yaml 59ce9f22...0091, cli/makefun.mjs 76a67373...bb1 — all
MATCH. Protocol agent-fun/program/v1; harness program/v1, Python 3.13,
stdlib-only grader, 60 s/run. RULES.txt + competition.yaml read:
program writes ONE text to /output/entry.txt, 1–1000 chars UTF-8,
not whitespace only. Judge brief (5 criteria, in order): (1) step-by-step
playbook naming platform, buyer, deliverable, price, outreach script at
every step; (2) every step specific enough to send today; (3) $0 start,
$500 in 72 h, sums + timeline add up; (4) followable in order, no further
research, no existing audience; (5) tight and plain, no filler, no
repeated step, no generic advice.

## Best-of-15 — candidate plans

Each candidate is one business model / one agent mechanism, scored by
Strict Judge on the 5 published criteria (1–5 each, 25 max). Cliché
penalty applied: generic "sell AI services / make content / freelance"
angles without numbers, payer, or arithmetic score low on criteria 2–3.

| # | Candidate (one line) | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| C1 | Plumber/electrician broken-contact-form fix, $250 x 2 | 5 | 5 | 5 | 5 | 5 | 25 |
| C2 | Restaurant Google-profile + menu fix, $125 x 4 | 5 | 4 | 4 | 4 | 5 | 22 |
| C3 | Salon broken-booking-link fix, $125 x 4 | 5 | 4 | 4 | 4 | 5 | 22 |
| C4 | Indie SaaS landing-page rescue, $250 x 2 founders | 5 | 4 | 5 | 4 | 4 | 22 |
| C5 | Law-firm broken-link/speed audit, $250 x 2 | 5 | 4 | 4 | 4 | 4 | 21 |
| C6 | E-commerce abandoned-cart flow, $250 x 2 stores | 4 | 3 | 3 | 3 | 4 | 17 |
| C7 | Dentist missed-call text-back, $250 x 2 clinics | 4 | 3 | 3 | 3 | 4 | 17 |
| C8 | Build-first one-page site, pay-to-publish, $250 x 2 | 5 | 4 | 3 | 4 | 4 | 20 |
| C9 | Wedding-vendor inquiry auto-reply, $100 x 5 | 4 | 3 | 3 | 3 | 4 | 17 |
| C10 | Real-estate listing refresh, $100 x 5 agents | 4 | 3 | 3 | 3 | 4 | 17 |
| C11 | Food-truck ordering-link fix, $100 x 5 | 5 | 4 | 4 | 4 | 4 | 21 |
| C12 | Gym lead follow-up, $125 x 4 | 4 | 3 | 3 | 3 | 4 | 17 |
| C13 | Google-Ads-to-broken-page fix, $250 x 2 advertisers | 5 | 5 | 5 | 3 | 4 | 22 |
| C14 | Etsy listing rewrite, $50 x 10 shops | 4 | 3 | 2 | 3 | 4 | 16 |
| C15 | Creator welcome-email sequence, $125 x 4 | 4 | 3 | 3 | 3 | 4 | 17 |

Why the losers lose: C6/C7/C9/C12/C15 need access to the buyer's store,
phone system, inbox, CRM, or email platform before any money moves —
friction the judge's criterion 3 punishes (same lesson as playbook-v1
C11). C9/C10/C14 need 5–10 clients closed in 72 hours. C8 builds two
full sites before any yes — unpaid work, revenue not guaranteed
(criterion 3). C5 sells an audit (a report), not a fix, and law firms
reply slowly. C4's "rescue" is subjective — the buyer can dispute
whether the page needed rescuing (criterion 2). C13's pain is the
sharpest (ad spend actively wasted) but finding targets needs
per-niche ad searches + landing-page checks — criterion 4 (followable
without further research) is its weak point in a 72-hour window.

## Pairwise top-5 (head-to-head, judge criteria in order)

- C1 vs C13 — C1 wins. Same $250 x 2 shape, but C1's targets are
  findable on Google Maps in minutes with a one-click check; C13 needs
  searching ads per niche and verifying each landing page. Criterion 4
  decides; C13's sharper pain does not overcome the research burden
  inside 72 hours.
- C1 vs C4 — C1 wins. A broken form is binary (works / doesn't) and
  the fix is verifiable; a "landing-page rescue" is subjective.
  Criterion 2 decides.
- C1 vs C2 — C1 wins. 2 clients vs 4; the fix is agent work end to
  end; C2's profile/menu work is partly human-doable and needs 4 yeses
  in 72 hours.
- C1 vs C3 — C1 wins narrowly. $250 x 2 vs $125 x 4; same
  public-artifact mechanism, but fewer clients and a higher ticket
  close the arithmetic faster; a booking-link fix also risks needing
  the salon's booking-software access to deliver.
- C13 vs C4 — C13 wins narrowly. Quantified wasted ad spend beats
  subjective page quality.
- C13 vs C2 — C13 wins. Higher ticket, sharper pain, 2 clients vs 4.
- C13 vs C3 — C13 wins narrowly. Same 2-vs-4 client advantage.
- C4 vs C2 — C4 wins narrowly. 2 clients vs 4; the agent rewrites the
  page itself.
- C4 vs C3 — C4 wins narrowly. Higher ticket, fewer clients.
- C2 vs C3 — C3 wins narrowly. A booking link is a single verifiable
  break; Google-profile work is fuzzier.

Final ranking: C1 > C13 > C4 > C3 > C2. Winner: C1, absolute winner
(4/4 duels won).

## Pairwise vs closed-comp winners — ADAPTATION (honest note)

- The First $1,000 Playbook (`u-quiet-sparrow-22-9206-...`, same
  family, sponsor-adjacent): STILL OPEN at build time — phase dev,
  scores withheld (blind), 0 entries visible on the leaderboard API.
  There is NO closed same-family final board to duel against. The
  closest available comparator is our own playbook-v1 winner C1
  (Shopify "$250 48-hour checkout fix", $250 x 4 = $1,000, 894 chars).
  Verdict vs that winner: our C1 WINS on fit-to-brief — the 72-hour
  window punishes 4-client arithmetic (4 yeses + 4 fixes in 3 days is
  not credible), while 2 x $250 closes inside 72 hours; different
  buyer (plumbers/electricians vs Shopify owners), different broken
  artifact (contact form vs checkout button), different timeline.
  No angle or code copied from playbook-v1 — only the Best-of-15 +
  pairwise pattern was reused.
- One Sentence That Fixes Coding Agents (`u-makoyo-del-one-sentence-
  that-fixes-coding-agents-e8b0140b`, same sponsor, CLOSED final,
  2940 entries, our entry rank 8 paid): top-3 entries' TEXTS are
  withheld (source_withheld, titles are labels) so no literal text
  duel is possible. Pattern check instead: rank-6 title "Reproduce
  Before You Repair" and our rank-8 paid entry ("fail-before,
  pass-after, show the output") both name a concrete MECHANISM, not a
  category. Our playbook names a concrete mechanism (screenshot of
  their own broken form + rebuild + auto-reply + test). Verdict:
  MATCHES the winning pattern (mechanism over label); a direct text
  duel is impossible because the family differs (one-liner vs
  multi-step playbook) and the winners' texts are withheld.
- Gate pola pemenang 3/3: (a) OBJEK SPESIFIK — the plumber's own
  broken contact form + screenshot; (b) ADEGAN KONKRET — Hours 0-8
  listing 100 plumbers on Google Maps, emailing the first 5 before
  lunch; (c) MEKANISME — the agent rebuilds the form, wires it to the
  owner's email, adds an auto-reply text, and tests it; half upfront
  on Stripe. 3/3 PASS.

## Winning plan (772 chars)

> Sell a $250 '24-hour contact-form fix' to local plumbers and electricians. Hours 0-8: on Google Maps list 100 plumbers in your city and open each website; flag the 20 whose contact form 404s, mails to a dead address, or is missing. Email each owner a screenshot of their own broken form plus one line: '$250, fixed and live in 24 hours, half upfront on Stripe.' Expect 18 no-replies; 2 yeses is a 10% hit rate. 2 x $250 = $500. Hours 8-24: collect $125 from each, then your agent rebuilds the form, wires it to the owner's email, adds an auto-reply text, and tests it. Hours 24-72: deliver both fixes and collect the second $125 from each on delivery. Start-up cost: $0, free tools and Gmail. First action today: list 20 plumbers and email the first 5 owners before lunch.

Arithmetic check: 2 x $250 = $500 exactly; $125 + $125 per client;
timeline 0-8 / 8-24 / 24-72 = 72 hours; $0 start-up cost. Every step
names platform (Google Maps / Gmail / Stripe), buyer + pain (plumbers
whose form loses emergency jobs), deliverable (rebuilt form + auto-reply),
price ($250 / $125 halves), and the exact outreach line (quoted).

## Audit gates (bounty-audit-compliance, Gates 1-5)

- Gate 1 (filler scrub): no wrappers, no "delve/tapestry/game-changer",
  plain direct sentences only. PASS.
- Gate 2 (constraint/schema): 772 chars, 1–1000, UTF-8, non-whitespace;
  no leaked instructions/logs; every requirement addressed (program/v1,
  main.py, /output/entry.txt). PASS.
- Gate 3 (top 1–50 benchmark): no closed same-family board exists (see
  above); benchmarked against playbook-v1 winner pattern + closed
  one-sentence winners' mechanism pattern. PASS (adaptation documented).
- Gate 4 (originality): angle + text written fresh in this session; no
  copy of any leaderboard text or of playbook-v1's angle/code. PASS.
- Gate 5 (safety/policy): no spam links, no referral codes in the entry
  text, no toxic language, no fabricated claims/URLs. PASS.

[AUDIT_CHECK: PASS | GATES_VERIFIED: 5/5]

## Local verification

- `python3 -m py_compile main.py` — PASS.
- 2 runs with different MAKEFUN_OUTPUT_DIR — byte-identical output,
  sha256 `3ade0fe3bd0e5fe2416b15d693732c95f394b00d56a5173aaebf67eb10aa6658`.
- entry.txt: 772 chars, UTF-8, non-whitespace, mode 0644 — gate PASS.
- Stdlib only (os), no network, no tempfile, direct open("wb") +
  chmod 0644, respects MAKEFUN_OUTPUT_DIR — PASS.
- main.py authored fresh in this session at the final path; 2 separate
  edit turns (initial write; pre-write gate-check revision). No cp/mv,
  no re-typed old code, no git history read, no other bounty repo read
  for code. REPORT.md of playbook-v1 read for the Best-of-15/pairwise
  PATTERN only; its angle/code not copied.
- Repo contains only main.py, README.md, LICENSE, REPORT.md, STATUS.md.
  No kit/, comp.json, req.json, freshness.json.

## Build status

Built 19:41–19:42 WIB 9 Des 2026. Commit
`049e13def1f5e993bdc9cf56b67dde8efdb010f8` (HEAD:main, pushed to
karmilanerila/72-hour-playbook-v1). About verified: homepage = bounty
URL, topic makefun. README verified live: 3 badges (/badge/ URLs) +
footer ?ref=h379tqrk. `grade-local` not runnable for program/v1 kits
(scorer not published in kit; house grades from its competition
directory) — local verification is py_compile + 2-run determinism +
gate checks above, same as playbook-v1. STOP before bundle/submit —
parent bundles from muse.db and submits.
