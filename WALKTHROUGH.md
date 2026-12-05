# Live walkthrough script (about 10 minutes, plus questions)

Open the app before you start. Sidebar: as-of date 5 Dec 2026, threshold 3.25.

## 0:00 Opening (30 s)
"The brief asks where to start in three accounts Capgemini already serves, and what to leave alone.
I built a tool on one principle: **AI reads, rules decide, people approve.** Gemini interprets
messy inputs. Rules that you can audit set every label. A person signs off every card."

## 0:30 Shortlist tab (2 min)
- Three columns, one per account. Each shows a calendar line and **expansion ✓ / whitespace ✓** chips.
- VW: **V2** ONE.CRM to agentic sales (expansion) and **V1** AI estate control tower (whitespace), then **V3**, the December engineering tenders: Validate first within 48 hours.
- BMW: **B1** after-sales agents on ConnectedDrive and **B2** AI portfolio management; **B3** waits on IBM and NTT DATA scope.
- Mercedes: **M1** mainframe exit by 2027, timed to the new CIO's first 100 days. **M2** appears as a *coverage pick*, because the brief requires a whitespace idea on every account.
- Open **Do not pursue (7)** under Mercedes: "HCLTech holds workplace to Dec 2031. Every no has a reason and a reopen date."
- Scroll to **One offer, three accounts**: "P1 is the same offer at all three. Prove it at BMW first, where the CIO's 12-month payback rule makes value measurable."

## 2:30 Idea cards → B2 (2 min)
- **Why now**: each claim links to a dated source. Hover over a tag to see the fact.
- **Triggers**: grade badges; ✅ marks an A-grade, account-specific trigger from the last six months. Without one, nothing can be Pursue.
- **Rules trace**: "R3 was checked and suppressed: B2 governs the agents BMW's hubs build; it does not build them."
- **MEDDPICC 7/8**: BMW published its own decision criterion. Champion stays at 0: "the tool never claims to know who will sell for us inside the client". The discovery questions cover that gap.
- **Capability matched** and **What is incremental**: "This is what we add to work already under way, and why the client should care."
- Switch to **V2**: the red chip says **Adds to open pursuit OP-VW-01**. "This is not new demand. It goes to the pursuit owner as extra scope, and the header counts it separately."
- **Evidence confidence** and **What is missing**: "The tool says what it does not know, and that list is the account team's to-do."
- **Next step**: a warm channel only. German law (§7 UWG) rules out cold marketing email.
- Human review → tick the four checks → **Approve for outreach** (disabled until all four are ticked). Then **Record outcome**, e.g. "Meeting held". Every action is logged with time and reviewer.

## 4:30 Test an idea: the AI step (2 min)
- **Trap: battery passport** → Interpret and test. Show the interpretation table: Gemini found the reason given (a regulation) and the signals it relies on. Then **Do not pursue, R4**: the deadline is not a buying signal, and certified Catena-X tools already exist.
- **Trap: peer deal** (Stellantis) → R4: "a peer's deal shapes the offer, never the timing". The card points to V1 as the VW-specific version.
- **New: warranty triage** → Validate first: "new ideas are capped until a person sizes them".
- Point out: "Gemini's schema has no label field. It cannot say Pursue even if it wanted to."

## 6:30 What-if (2 min)
- **W1** → Run: "One verified fact, Capgemini Engineering confirmed as a VW supplier, moves V3 to Pursue."
- **W3** → Run: "The scores reach Pursue now, but BMW's 12-month payback rule holds B3 at Validate first. Account rules beat generic scoring."
- **W7** → Run: "If the EE-PDM contract is still live, Mercedes' new PLM.AI programme makes M4 a second Pursue, and its evidence confidence rises. That is the cheapest fact to check at Mercedes."

## 8:30 Evaluation (1 min)
- **Run evaluation**: 40 of 40 labels match the answer key, 26 of 26 scenarios pass, no critical misses.
- Honest limit: "I wrote both the answer key and the rules. The next check is a second reviewer labelling 15 blind items, and field measures: meetings booked and qualified pipeline at 90 days."

## 9:30 Close (30 s)
"Start this week with V3, the 48-hour VW tender check. Offer M1 to the Mercedes CIO before early January. Build the P1 proof at BMW in Q1 2027. Leave SDV, workplace outsourcing and BPO with staff transfer alone. Each of those is locked, with a date when it reopens."

## Backup plan (if Gemini or Wi-Fi fails)
- Toggle **Use Gemini** off, or show **What-if → N4**. "Same labels offline. The model never decided anything."

## Likely questions
| Question | Short answer |
|---|---|
| Why not let the LLM rank? | Its output varies between identical calls. A label that changes on rerun cannot be defended to a client partner. |
| Where does the data come from? | 76 public sources, graded A/B/C, each fact in our own words with a link. No LinkedIn scraping, no client data. |
| What would production need? | CRM and contract data for presence and access, a paid enterprise Gemini endpoint, a data-protection notice, quarterly refresh. |
| Is this high-risk under the AI Act? | No. It ranks companies and offers, not people. Review and an audit log are built in anyway. |
| How do outcomes improve the tool? | Each outcome is logged per offer. Each quarter, offers with low meeting or qualification rates lose weight, and a rule that kept blocking ideas that later won gets reviewed. |
| How do you know it creates demand? | It does not prove that. The pilot measures: share of Pursue ideas accepted, meetings in 30 days, qualified pipeline at 90 days, DNP calls overturned. |
