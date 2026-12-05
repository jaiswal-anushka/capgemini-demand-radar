"""ideas.csv: the 19 scored ideas (step 12, gold v1.1) and the 21 do-not-pursue
candidates (step 13). Scores are analyst scores with a written basis; the engine
re-derives U from the decision window and applies the proof-recency cap to R.
Text fields carry [signal_id] tags so every dated claim is traceable."""
import csv
import sys
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "data")
COLS = ["idea_id", "account", "unit", "title", "theme_id", "subtheme", "idea_type", "pattern", "status",
        "window_end", "window_basis", "V", "value_class", "value_basis", "P", "payback_months", "R", "proof_ids",
        "proof_basis", "A", "access_basis", "trigger_ids", "metric_signal_ids", "decision_point_ids",
        "published_criteria", "what", "why_now", "assumptions", "cost_out", "buyer_ids", "buying_group",
        "next_step", "channel", "partner", "proof_offer", "overlap", "touches_incumbent", "works_on_incumbent",
        "owner_needs_si", "brings_ip_or_bot", "requires_staff_transfer", "removes_work_not_people", "follow_on",
        "supplier_gap", "guard_basis", "discovery_questions", "capability_ids", "incremental"]
ROWS = []


def idea(**k):
    missing = set(k) - set(COLS)
    assert not missing, missing
    ROWS.append({c: k.get(c, "") for c in COLS})


Y = "yes"

# ---------------------------------------------------------------- Mercedes
idea(idea_id="M1", account="Mercedes", title="Mainframe exit by 2027", theme_id="T2", idea_type="expansion", pattern="P2", status="scored",
     window_end="2027-01-08", window_basis="New CIO's first 100 days end about 8 Jan 2027 [MB-S01]",
     V="4.5", value_class="M-L", value_basis="Remaining half of the mainframe estate", P="4", payback_months="18",
     R="5", proof_ids="PF-MB-01;PF-MB-02", proof_basis="GO2Cloud moved about half the estate to AWS (named proof)",
     A="4", access_basis="Open, but AWS ProServe can self-deliver and Infosys holds application support",
     trigger_ids="MB-S01;MB-S02;MB-S03;MB-S09", metric_signal_ids="MB-S02;MB-S03", decision_point_ids="MB-S01;MB-S02",
     what="Outcome-priced factory for the remaining mainframe estate: GO2Cloud method plus AWS Transform COBOL-to-Java, test automation and Phase 0 knowledge capture.",
     why_now="Project Bertha targets a mainframe exit by 2027 [MB-S02]. The remaining applications are moving to AWS with agentic AI, and applications are to be cut by up to 60% [MB-S03]. A new CIO took over on 1 Oct 2026; his first 100 days end in early January 2027 [MB-S01]. Staff who hold mainframe knowledge can leave in the Dec 2026 to Sep 2027 exit window [MB-S09].",
     assumptions="The remaining estate is not already contracted to another SI; AWS ProServe welcomes an assurance partner rather than self-delivering everything; knowledge capture is funded inside Bertha.",
     buyer_ids="MB-MALOTTKI;MB-WILHELM;MB-SEEGER",
     buying_group="CIO (economic buyer); CFO (finance); Board member for People and Enterprise Tech (sponsor); Bertha programme lead (technical owner); procurement",
     next_step="Offer a one-page 'Bertha 2027 assurance' brief to the CIO office through the AWS account team before his first 100 days end.",
     channel="partner_cosell", partner="AWS", proof_offer="Phase 0 knowledge capture on one application cluster: fixed price, about 6 weeks.",
     overlap="AWS ProServe (partner that can also deliver); Infosys (application support to about 2028)",
     discovery_questions="Which application clusters are still on the mainframe, and which have no one left who fully understands them?|Beyond what AWS provides itself, what would you need from an assurance partner: speed, knowledge capture or shared risk?|Who on the Bertha programme personally carries the 2027 date?")

idea(idea_id="M2", account="Mercedes", title="Governance of n8n, Copilot and Direct Chat", theme_id="T1", subtheme="governance", idea_type="whitespace", pattern="P1", status="scored",
     window_end="2027-04-30", window_basis="New CIO's first-year agenda; governance must precede Annex III planning",
     V="2.5", value_class="S-M", value_basis="Governance service for citizen-built AI", P="4", payback_months="12",
     R="1.5", proof_ids="", proof_basis="No OEM proof for AI governance; P1 proof to be built at BMW first",
     A="3", access_basis="Contested: strong internal AI centre of competence",
     trigger_ids="MB-S04;MB-S05;REG-S02", metric_signal_ids="", decision_point_ids="",
     what="Governance and value tracking for citizen-built AI: inventory of n8n workflows, Copilot agents and Direct Chat use, AI Act classification and works-council-ready controls.",
     why_now="Mercedes self-hosts n8n for employee automation since 12 May 2026 [MB-S04] and rolled out Copilot to administrative and production-related staff on 3 Mar 2026 [MB-S05]. AI Act high-risk duties for Annex III systems start on 2 Dec 2027 [REG-S02].",
     assumptions="The internal AI centre of competence does not already cover governance and value tracking; the P1 proof from BMW is available by Q2 2027.",
     buyer_ids="MB-MALOTTKI;MB-SEEGER", buying_group="CIO; Board member for People and Enterprise Tech; internal AI centre of competence; works council",
     next_step="Ask the Mercedes account team whether the internal AI centre of competence already covers governance; if not, offer the BMW-proven value audit.",
     channel="client_contact", partner="", proof_offer="AI estate value audit for one division: about 8 weeks.",
     overlap="Internal AI centre of competence", follow_on=Y, guard_basis="Follow-on need after the n8n and Copilot decisions")

idea(idea_id="M3", account="Mercedes", title="SAP waves plus 60% application cut", theme_id="T3", idea_type="bridge", status="scored",
     window_end="2027-05-31", window_basis="2027 wave planning after the OneERP move",
     V="4", value_class="M-L", value_basis="Multi-year SAP waves plus rationalisation", P="3", payback_months="18",
     R="2", proof_ids="PF-GEN-01", proof_basis="SAP and rationalisation proof elsewhere; eAPM method at BMW",
     A="3", access_basis="Contested: AWS and SAP own the waves",
     trigger_ids="MB-S03;MB-S01", metric_signal_ids="MB-S03", decision_point_ids="",
     what="SAP migration waves after OneERP plus an application-rationalisation factory toward the 60% cut, through the AWS and SAP partner route.",
     why_now="OneERP moved to RISE on AWS in nine months and Mercedes plans to cut applications by up to 60% [MB-S03]. A new CIO took over on 1 Oct 2026 [MB-S01].",
     assumptions="AWS and SAP need SI throughput for later waves; no other SI holds the rationalisation scope.",
     buyer_ids="MB-MALOTTKI", buying_group="CIO; head of global SAP strategy (role); procurement",
     next_step="Ask the AWS and SAP partner teams about wave capacity and partner slots for 2027.",
     channel="partner_cosell", partner="AWS; SAP", proof_offer="Application-rationalisation assessment for one domain: 6 to 8 weeks.",
     overlap="AWS; SAP", touches_incumbent="I-MB-04", owner_needs_si=Y, guard_basis="Waves exceed the owners' capacity; partner route exists")

idea(idea_id="M4", account="Mercedes", title="EE-PDM to agentic E/E data (PLM.AI)", theme_id="T4", subtheme="ee_data", idea_type="expansion", pattern="P3", status="scored",
     window_end="2027-04-15", window_basis="PLM.AI integration scope set in Q1 2027 [MB-S06]",
     V="3", value_class="M", value_basis="Part of a EUR 500m programme, not a single application", P="3", payback_months="18",
     R="4", proof_ids="PF-MB-03", proof_basis="EE-PDM maintained since 2008; last public extension to 2024 (proof older than 24 months)",
     A="3", access_basis="Contested: CONTACT and Siemens own the platform; access via integration",
     trigger_ids="MB-S06", metric_signal_ids="MB-S06", decision_point_ids="",
     what="Connect or migrate EE-PDM's E/E product data into the PLM.AI backbone and curate it for agentic development.",
     why_now="Mercedes launched PLM.AI on 16 Oct 2026: about EUR 500m with CONTACT Software and Siemens, for up to 30% faster development [MB-S06].",
     assumptions="EE-PDM status after 2024 is unverified: the idea assumes Capgemini's role is still current (the last public extension ran to 2024). CONTACT and Siemens are not contracted for the E/E data migration.",
     buyer_ids="MB-BURZER;MB-MALOTTKI", buying_group="CTO (owner of PLM.AI); CIO; E/E development leads; procurement",
     next_step="Ask the Mercedes account team to confirm the EE-PDM contract before the PLM.AI integration scope is set in Q1 2027.",
     channel="client_contact", partner="", proof_offer="E/E data readiness assessment for PLM.AI: about 6 weeks.",
     overlap="CONTACT Software; Siemens; MBRDI", touches_incumbent="I-MB-05", owner_needs_si=Y, guard_basis="Integration of E/E data around the core platform, not the core build")

idea(idea_id="M5", account="Mercedes", title="AI-SDLC co-delivery with MBRDI", theme_id="T5", idea_type="expansion", status="scored",
     window_end="2027-09-30", window_basis="MBRDI 2027 capability planning",
     V="3", value_class="M", value_basis="Method and peak capacity, not staff substitution", P="3", payback_months="18",
     R="3.5", proof_ids="PF-MB-04", proof_basis="MBRDI ADM award Sep 2020 for five years; renewal not public",
     A="2", access_basis="Captive-first preference at MBRDI",
     trigger_ids="MB-S13", metric_signal_ids="", decision_point_ids="",
     what="Co-deliver AI-assisted software development with MBRDI: method, tooling and peak capacity rather than staff substitution.",
     why_now="Mercedes is growing India's role in software and AI, with MBRDI as the captive hub (4 Nov 2026) [MB-S13].",
     assumptions="MBRDI wants an external AI-SDLC method; Capgemini's MBRDI relationship is still live.",
     buyer_ids="MB-MALOTTKI", buying_group="CIO; MBRDI leadership (role); engineering leads",
     next_step="Ask Capgemini India's MBRDI relationship team whether the 2020 ADM contract was renewed.",
     channel="client_contact", partner="", proof_offer="AI-SDLC productivity baseline on one team.",
     overlap="MBRDI (captive)", brings_ip_or_bot=Y, guard_basis="Brings AI-SDLC method and peak capacity the captive lacks")

idea(idea_id="M6", account="Mercedes", title="Infosys-scope re-tender (around 2028)", theme_id="T9", subtheme="app_support", idea_type="whitespace", status="scored",
     window_end="2028-06-30", window_basis="Re-tender preparation ahead of the contract end around 2028 [MB-S08]",
     V="5", value_class="L", value_basis="Re-tender pool (remaining Infosys scope)", P="2", payback_months="30",
     R="2", proof_ids="", proof_basis="Application operations proof elsewhere", A="3", access_basis="Contested: Infosys incumbent; HCLTech precedent",
     trigger_ids="MB-S08;MB-S07", metric_signal_ids="", decision_point_ids="",
     what="Prepare for the re-tender of Infosys' remaining application scope around 2028 with an AI-led application-operations model.",
     why_now="Infosys' eight-year contract from Dec 2020 ends about 2028, and its workplace scope has already moved to HCLTech, a precedent for displacing an incumbent [MB-S08] [MB-S07].",
     assumptions="The remaining Infosys scope is material; Mercedes re-tenders rather than extends.",
     buyer_ids="MB-MALOTTKI;MB-SEEGER", buying_group="CIO; Board member for People and Enterprise Tech; procurement",
     next_step="Build a pre-tender point of view with the new CIO's office during 2027.",
     channel="briefing", partner="", proof_offer="AI-led application operations diagnostic.",
     overlap="Infosys; HCLTech", guard_basis="Named buyer and a dated contract end")

# ---------------------------------------------------------------- BMW
idea(idea_id="B1", account="BMW", title="Agentic after-sales on connected-car data", theme_id="T6", idea_type="expansion", pattern="P4", status="scored",
     window_end="2027-02-28", window_basis="Agents must be in build in Q1 2027 to be live for the first agency markets in mid-2027 [BMW-S02]",
     V="3", value_class="M", value_basis="Agent layer on an existing platform", P="5", payback_months="12",
     R="5", proof_ids="PF-BMW-01;PF-BMW-02;PF-BMW-03", proof_basis="Capgemini is single development and operations supplier for the ConnectedDrive platform",
     A="5", access_basis="Open: no after-sales AI SI named",
     trigger_ids="BMW-S02;BMW-S03", metric_signal_ids="BMW-S02", decision_point_ids="BMW-S02",
     what="Agents for workshops, dealers and customers on the ConnectedDrive backend and analytics platform Capgemini runs: diagnostics summaries, warranty triage, proactive service offers and a first-line agent in front of the ISPI Next desk.",
     why_now="BMW's agency sales model starts in the first European markets in mid-2027, with AI as the backbone of the new sales system [BMW-S02]. Germany moved to 1 Jul 2028 because BMW needs more time for processes and IT [BMW-S03].",
     assumptions="The ConnectedDrive and ISPI Next contracts are active; Sales owns the budget; connected-car data may be used in the sales domain (consent, Data Act); the agency-platform integrator is not public.",
     buyer_ids="BMW-GOLLER;BMW-DURACH", buying_group="Board member Customer, Brands, Sales (economic buyer); SVP Connected Company; after-sales head; ConnectedDrive IT; procurement",
     next_step="Send a two-page proposal to the SVP Connected Company through Capgemini's ConnectedDrive delivery leadership; offer a one-market MINI pilot.",
     channel="client_contact", partner="AWS", proof_offer="One-market agent pilot (for example one MINI market): 10 to 12 weeks.",
     overlap="AWS ProServe; BMW hubs; unknown agency-platform integrator",
     discovery_questions="Which after-sales journeys move to BMW's own customer relationship in mid-2027, and which stay with dealers?|What would year-one success look like for connected-car service revenue?|Who in after-sales will own the agents once they are live?")

idea(idea_id="B2", account="BMW", title="eAPM extended to AI portfolio management", theme_id="T1", subtheme="governance", idea_type="bridge", pattern="P1", status="scored",
     window_end="2027-04-30", window_basis="'Further measures' decided by spring 2027 [BMW-S01]",
     V="2.5", value_class="S-M", value_basis="Value audit, then managed service", P="5", payback_months="12",
     R="4", proof_ids="PF-BMW-04;PF-BMW-02", proof_basis="eAPM covers about 5,200 applications (adjacent proof at BMW)",
     A="5", access_basis="Open: no AI value tool chosen publicly",
     trigger_ids="BMW-S01;BMW-S04;BMW-S07;BMW-S14", metric_signal_ids="BMW-S15;BMW-S01", decision_point_ids="BMW-S01",
     published_criteria="Agentic projects must self-finance within about 12 months (CIO) [BMW-S04]",
     what="Extend eAPM to AI apps and agents: inventory, run-cost, realised value, a 12-month payback check, AI Act class and retirement.",
     why_now="The CIO requires agentic projects to self-finance within about a year [BMW-S04]. BMW will cut 20% of divisions and managers by mid-2027 using AI and decide further measures by spring 2027 [BMW-S01]. AIconic alone has 10 agents and 1,800+ active users [BMW-S07].",
     assumptions="No AI value-tracking tool has been chosen; the eAPM engagement is still active; the hubs accept governance from an external partner.",
     buyer_ids="BMW-DECKER;BMW-MERTL", buying_group="CIO (economic buyer); CFO (value tracking against the AI value target); Purchasing (AIconic owners); hub leads",
     next_step="Offer a fixed-price 50-agent value audit to the CIO office through the eAPM delivery team before the spring 2027 decisions.",
     channel="client_contact", partner="", proof_offer="Fixed-price value audit of 50 agents: about 6 weeks.",
     overlap="IBM watsonx.governance; BMW TechWorks hubs build the agents", brings_ip_or_bot=Y, follow_on=Y,
     guard_basis="Governs agents the hubs build; does not build them",
     discovery_questions="How many agents are live across the hubs today, and how many have a measured value?|Does the 12-month rule apply per agent or per portfolio?|Who in Finance signs off AI value claims?")

idea(idea_id="B3", account="BMW", title="AI-native admin process redesign", theme_id="T11", idea_type="whitespace", pattern="P5", status="scored",
     window_end="2027-02-28", window_basis="Measures must start in Q1 2027 to land before the mid-2027 cut [BMW-S01]",
     V="4", value_class="M-L", value_basis="Admin functions behind a 20% management cut", P="4", payback_months="12",
     R="3", proof_ids="PF-BMW-05", proof_basis="Process mining at BMW's IT User Care Center (adjacent)",
     A="2.5", access_basis="Contested: IBM and NTT DATA hold related scope",
     trigger_ids="BMW-S01;BMW-S05", metric_signal_ids="BMW-S01", decision_point_ids="BMW-S01",
     what="Process mining plus agents plus knowledge capture for admin functions behind the 20% management cut: remove work, not people.",
     why_now="BMW will cut 20% of divisions and managers by mid-2027 using AI [BMW-S01]. About 8,000 voluntary exits, mostly in administration and development, run to the end of 2027 [BMW-S05].",
     assumptions="IBM and NTT DATA scopes do not already cover it; exits stay voluntary (no staff transfer); fixed-price pilots pay back within 12 months.",
     buyer_ids="BMW-MERTL", buying_group="Board member for People (role, name to confirm); CFO; works council; process owners",
     next_step="Map IBM and NTT DATA scope through the BMW account team before the spring 2027 decisions.",
     channel="client_contact", partner="", proof_offer="Process-mining diagnostic of one admin process: about 6 weeks.",
     overlap="IBM; NTT DATA", removes_work_not_people=Y, guard_basis="Removes work, not people; voluntary exits only")

idea(idea_id="B4", account="BMW", title="AWS Transform migration throughput", theme_id="T2", idea_type="expansion", pattern="P2", status="scored",
     window_end="2027-09-30", window_basis="Later waves of BMW's own mainframe factory",
     V="3", value_class="M", value_basis="Capacity for later waves", P="3", payback_months="18",
     R="3", proof_ids="PF-GEN-01", proof_basis="ConnectedDrive cloud migration at BMW; GO2Cloud elsewhere",
     A="3", access_basis="Contested: AWS ProServe and BMW hubs",
     trigger_ids="BMW-S11", metric_signal_ids="", decision_point_ids="",
     what="Add migration throughput to BMW's own AWS Transform mainframe factory.",
     why_now="BMW's factory with AWS ProServe and its hubs moved 7 applications in 6 months (re:Invent 2025) [BMW-S11].",
     assumptions="The remaining estate is large enough to need more capacity; the hubs cannot cover it; Accenture and Infosys scope at BMW is unknown.",
     buyer_ids="BMW-DECKER", buying_group="CIO; mainframe factory lead (role); AWS account team",
     next_step="Ask the AWS account team whether BMW's factory needs an SI for later waves.",
     channel="partner_cosell", partner="AWS", proof_offer="GO2Cloud reference session (Mercedes) for BMW's factory leads.",
     overlap="AWS ProServe; BMW hubs")

idea(idea_id="B5", account="BMW", title="3DEXPERIENCE and LIM engineering data", theme_id="T4", idea_type="whitespace", pattern="P3", status="scored",
     window_end="2027-10-31", window_basis="Engineering platform roll-out milestones",
     V="3", value_class="M", value_basis="Data preparation for engineering AI", P="2", payback_months="30",
     R="3", proof_ids="", proof_basis="Effectivity control at BMW (adjacent); PLM proof elsewhere",
     A="3", access_basis="Contested: Dassault, Mistral and the hubs",
     trigger_ids="BMW-S06;BMW-S13", metric_signal_ids="", decision_point_ids="",
     what="Engineering-data curation for 3DEXPERIENCE and BMW's large industry models.",
     why_now="Under the Mistral partnership announced on 28 May 2026, Mistral AI trains models on over a petabyte of BMW crash-simulation data [BMW-S06]; 3DEXPERIENCE serves about 17,000 users [BMW-S13].",
     assumptions="Dassault and Mistral leave data preparation to partners; effectivity-control proof transfers to engineering data.",
     buyer_ids="BMW-DECKER", buying_group="CIO; Development board division (role); simulation leads",
     next_step="Offer an engineering-data readiness session through the effectivity-control team.",
     channel="client_contact", partner="", proof_offer="Data-readiness assessment for one simulation domain.",
     overlap="Dassault; Mistral AI", guard_basis="Named buyer for a long-payback idea")

idea(idea_id="B6", account="BMW", title="Financial Services agentic servicing", theme_id="T7", subtheme="fs_servicing", idea_type="whitespace", status="scored",
     window_end="2028-01-31", window_basis="No dated decision point found",
     V="2", value_class="S", value_basis="Servicing processes at one division", P="3", payback_months="18",
     R="2", proof_ids="", proof_basis="Servicing-agent proof elsewhere only", A="4", access_basis="Open: no named incumbent",
     trigger_ids="BMW-S12", metric_signal_ids="", decision_point_ids="",
     what="Agentic servicing for BMW Financial Services: lease changes, collections and customer queries.",
     why_now="The former CIO now heads BMW Financial Services [BMW-S12].",
     assumptions="Financial Services has budget for agentic servicing; no SI is attached.",
     buyer_ids="BMW-BURESCH", buying_group="Head of Financial Services; FS IT; operations",
     next_step="Ask the BMW account team for an introduction to Financial Services through the former CIO relationship.",
     channel="client_contact", partner="", proof_offer="Servicing-agent pilot on one process.", overlap="")

# ---------------------------------------------------------------- VW
idea(idea_id="V1", account="VW", title="AI estate control tower", theme_id="T1", subtheme="governance", idea_type="whitespace", pattern="P1", status="scored",
     window_end="2027-03-31", window_basis="Q1 2027 Global IT TOP 10 sprint and 2027 AI budget allocation",
     V="4", value_class="M", value_basis="Group-wide AgentOps after an audit", P="4", payback_months="12",
     R="2", proof_ids="", proof_basis="No OEM proof yet; eAPM at BMW is the closest asset",
     A="5", access_basis="Open: no SI named for agent governance",
     trigger_ids="VW-S05;VW-S03;REG-S02", metric_signal_ids="VW-S03", decision_point_ids="",
     what="Eight-week AI value audit, then managed AgentOps for the agent and AI-app estate: inventory, run-cost, realised value and AI Act class, on Fabric/Purview and Bedrock guardrails.",
     why_now="More than 26,000 agents were active across VW Group in one month and 330,000+ employees have Copilot (Microsoft figures, 21 Oct 2026) [VW-S05]. VW targets up to EUR 4bn of AI efficiency by 2035 [VW-S03]. AI Act Annex III duties start on 2 Dec 2027 [REG-S02].",
     assumptions="No SI is attached to agent governance; Microsoft is willing to co-sell; the works council is consulted before agents act on employees' work.",
     cost_out="Retire unused agents and licences; evidence for the EUR 4bn efficiency target",
     buyer_ids="VW-VASSAROTTI;VW-STARS", buying_group="Head of Group Data and AI; Board member for IT (sponsor); CFO office (EUR 4bn target); CISO; works council",
     next_step="Ask the Microsoft account team for a joint session with Group Data and AI; offer a fixed-scope AI estate health check for one brand.",
     channel="partner_cosell", partner="Microsoft", proof_offer="AI estate inventory and value audit for one brand: about 8 weeks.",
     overlap="Microsoft services; VW internal governance team", follow_on=Y, guard_basis="Account triggers: 26k agents and the EUR 4bn target",
     discovery_questions="Who owns the inventory of the agents today?|How will the EUR 4bn efficiency target be measured, and by whom?|What does the works council need to see before agents act on employees' work?")

idea(idea_id="V2", account="VW", title="ONE.CRM to agentic sales and after-sales", theme_id="T7", idea_type="expansion", pattern="P4", status="scored",
     window_end="2027-03-31", window_basis="New sales board's first 180 days end 30 Mar 2027 [VW-S04]",
     V="3", value_class="S-M", value_basis="Agents on an existing template", P="4", payback_months="12",
     R="4", proof_ids="PF-VW-01", proof_basis="Capgemini built ONE.CRM; current contract phase not public",
     A="5", access_basis="Open on the platform Capgemini built",
     trigger_ids="VW-S04;VW-S06;VW-S18", metric_signal_ids="VW-S02", decision_point_ids="",
     what="Agents on the ONE.CRM Salesforce template: BEV lead follow-up, service booking and warranty triage, linked to Scorpion after-sales analytics; Capgemini as Agentforce delivery partner on the platform it built.",
     why_now="A new VW brand board member for sales and after-sales started on 1 Oct 2026 [VW-S04]. BEV orders are up 39% in nine months [VW-S18]. Agentforce is planned for ONE.CRM, which runs in 10 European markets [VW-S06].",
     assumptions="Capgemini's ONE.CRM run or next-phase contract is current (not public); Salesforce does not deliver Agentforce alone; the pilot shows a cost-out effect.",
     cost_out="Less manual lead handling and service booking inside the EUR 31bn cost programme",
     buyer_ids="VW-JAHN;VW-PAETOW", buying_group="Brand board member Sales (economic buyer); ONE.CRM business owner (champion candidate); Group Data and AI; Group IT; procurement",
     next_step="Confirm the ONE.CRM contract status with the VW account team this month, then propose a 10-week, two-market agent pilot with Salesforce.",
     channel="client_contact", partner="Salesforce", proof_offer="Two-market agent pilot: 10 weeks.",
     overlap="Salesforce native agents; Microsoft agents",
     discovery_questions="Is the next ONE.CRM phase already contracted, and with whom?|Which two markets would the new sales board choose for a pilot?|How will the brands choose between vendor-native agents and a custom agent layer?")

idea(idea_id="V3", account="VW", title="December engineering tenders", theme_id="T5", idea_type="whitespace", status="scored",
     window_end="2026-12-31", window_basis="Tender awards by December 2026; negotiation to February 2027 [VW-S07]",
     V="5", value_class="L", value_basis="Re-tender pool (over 80% of engineering volume)", P="3", payback_months="18",
     R="1.5", proof_ids="", proof_basis="Capgemini Engineering's VW supplier status is unverified",
     A="3", access_basis="Contested: open tender; Accenture-IAV",
     trigger_ids="VW-S07;VW-S08;VW-S09", metric_signal_ids="VW-S02", decision_point_ids="VW-S07",
     what="Confirm Capgemini Engineering's place in VW's engineering re-tender and bid the lots where it has proof, teaming with an invited mid-cap if needed.",
     why_now="VW is re-awarding over 80% of its engineering volume in about 20 tenders by December and aims to halve its providers [VW-S07]. VW is resetting engineering sourcing (IZB 2026) [VW-S08], and Accenture is taking 70% of IAV [VW-S09].",
     assumptions="Capgemini Engineering's approved-supplier status at VW is unknown (open item); missing this round may close VW's engineering channel for years.",
     cost_out="VW's aim: fewer providers at lower cost per engineering hour",
     buyer_ids="VW-SCHNAKE", buying_group="Board member for Procurement, VW brand; engineering purchasing leads; Technical Development",
     next_step="Confirm supplier status with Capgemini Engineering Germany within 48 hours; if invited, respond to the tender.",
     channel="tender", partner="", proof_offer="Tender response with AI-assisted engineering references.",
     overlap="Accenture-IAV; other engineering service providers")

idea(idea_id="V4", account="VW", unit="Audi", title="Bentley playbook to the Progressive group (XL2)", theme_id="T8", idea_type="expansion", status="scored",
     window_end="2027-09-30", window_basis="First Bentley results and Progressive-group 2028 planning",
     V="3", value_class="M", value_basis="Brand-group data and AI programme", P="3", payback_months="18",
     R="4", proof_ids="PF-VW-02;PF-VW-03", proof_basis="Bentley digital transformation lead (Jun 2026); XL2 with Audi",
     A="3", access_basis="Contested: brand-group buyer not named",
     trigger_ids="VW-S15", metric_signal_ids="", decision_point_ids="",
     what="Take the Bentley data, AI and manufacturing playbook to Audi and the Progressive brand group through XL2.",
     why_now="Bentley named Capgemini its digital transformation lead on 29 Jun 2026 [VW-S15].",
     assumptions="The Progressive group's IT buyer is not yet named; Bentley shows results during 2027.",
     cost_out="Shared data and AI foundation across brands",
     buyer_ids="", buying_group="Progressive brand-group CIO (to be named); Audi IT; XL2 leadership",
     next_step="Ask XL2 leadership to introduce the Bentley results to Audi IT.",
     channel="client_contact", partner="", proof_offer="Bentley reference visit plus a data-foundation assessment.",
     overlap="XL2 (Audi-Capgemini joint venture)")

idea(idea_id="V5", account="VW", title="GPC 2.0 migration factory", theme_id="T2", idea_type="whitespace", pattern="P2", status="scored",
     window_end="2027-09-30", window_basis="GPC 2.0 migration waves during 2027",
     V="4", value_class="M-L", value_basis="Migration volume onto the new private cloud", P="3", payback_months="18",
     R="2", proof_ids="PF-GEN-01", proof_basis="Migration proof elsewhere (GO2Cloud method)", A="3", access_basis="Contested: T-Systems may self-deliver",
     trigger_ids="VW-S10", metric_signal_ids="", decision_point_ids="",
     what="Migration factory for workloads moving onto T-Systems' GPC 2.0 sovereign cloud, using the GO2Cloud and AWS Transform method.",
     why_now="VW Group relies on Deutsche Telekom's T Cloud (GPC 2.0) for its sovereign private cloud (12 Jun 2026) [VW-S10].",
     assumptions="T-Systems does not self-deliver all migrations; VW wants a second migration partner.",
     cost_out="Faster exit from legacy hosting",
     buyer_ids="VW-STARS", buying_group="Board member for IT; Group IT infrastructure (role); T-Systems alliance team",
     next_step="Ask T-Systems' alliance team whether GPC 2.0 migrations need partners.",
     channel="partner_cosell", partner="T-Systems", proof_offer="Migration assessment of one workload cluster.",
     overlap="T-Systems", touches_incumbent="I-VW-03", works_on_incumbent=Y, guard_basis="Works on the incumbent's platform; does not replace it")

idea(idea_id="V6", account="VW", unit="TRATON", title="TRATON-wide CRM and service AI", theme_id="T7", idea_type="expansion", pattern="P4", status="scored",
     window_end="2028-03-31", window_basis="No dated TRATON CRM decision found",
     V="2", value_class="S", value_basis="One brand group", P="3", payback_months="18",
     R="4", proof_ids="PF-VW-04", proof_basis="MAN dx.one Salesforce programme (adjacent)", A="4", access_basis="Open: no named CRM integrator at TRATON level",
     trigger_ids="VW-S16", metric_signal_ids="", decision_point_ids="",
     what="Extend the MAN dx.one Salesforce programme into TRATON-wide CRM and AI customer insight on TRATON ONE OS data.",
     why_now="TRATON unified truck software on TRATON ONE OS with Applied Intuition (1 Apr 2026) [VW-S16].",
     assumptions="Capgemini's dx.one role is current; TRATON buys CRM centrally.",
     cost_out="One CRM stack across truck brands",
     buyer_ids="", buying_group="TRATON CRM owner (to be named); MAN dx.one sponsor; Salesforce",
     next_step="Ask the MAN dx.one delivery lead for an introduction to TRATON's CRM owner.",
     channel="client_contact", partner="Salesforce", proof_offer="Customer-insight pilot for one TRATON brand.", overlap="Salesforce")

idea(idea_id="V7", account="VW", title="Captive shared-services AI (build-operate-transfer)", theme_id="T11", idea_type="whitespace", pattern="P5", status="scored",
     window_end="2027-10-31", window_basis="Future Plan cost milestones",
     V="3", value_class="M", value_basis="Process automation at the captive", P="3", payback_months="18",
     R="1.5", proof_ids="", proof_basis="No public BOT proof at VW", A="2", access_basis="Captive politics: Group Services prefers in-house",
     trigger_ids="VW-S17;VW-S02", metric_signal_ids="VW-S02", decision_point_ids="",
     what="Build-operate-transfer of AI-led process automation for VW Group Services, so the captive becomes the end customer of the transfer.",
     why_now="VW's Future Plan adds about 50,000 job cuts negotiated with works councils [VW-S17] inside a EUR 31bn cost programme [VW-S02].",
     assumptions="Group Services accepts an external build-operate-transfer partner; no staff transfer.",
     cost_out="Removes process work at the captive",
     buyer_ids="", buying_group="VW Group Services leadership (to be named); works council; Group IT",
     next_step="Explore a build-operate-transfer model with VW Group Services through the VW account team.",
     channel="client_contact", partner="", proof_offer="Process-mining diagnostic on one Group Services process.",
     overlap="VW Group Services (captive)", brings_ip_or_bot=Y, removes_work_not_people=Y,
     guard_basis="Build-operate-transfer to the captive; removes work, not people")

# ---------------------------------------------------------------- Do-not-pursue candidates (step 13)
def dnp(iid, account, title, theme, what, trigger_ids="", subtheme="", unit="", window_end="", **flags):
    idea(idea_id=iid, account=account, unit=unit, title=title, theme_id=theme, subtheme=subtheme, status="candidate",
         what=what, trigger_ids=trigger_ids, window_end=window_end, **flags)


dnp("D01", "VW", "SDV, zonal E/E architecture, vehicle OS", "T10", "Software-defined vehicle platform services for VW.", "VW-S14", subtheme="sdv", pattern="P6")
dnp("D02", "VW", "Porsche IT or AI transformation", "", "Take over Porsche's IT or AI transformation after the MHP sale.", "VW-S12", unit="Porsche")
dnp("D03", "VW", "Private cloud build or hosting", "T12", "Build or host VW's private cloud, or replace the factory cloud.", "VW-S10;VW-S11", subtheme="private_cloud")
dnp("D04", "VW", "Copilot or workplace AI roll-out", "T1", "Roll out Copilot or workplace AI across VW.", "VW-S05", subtheme="rollout", window_end="2026-10-21")
dnp("D05", "VW", "Battery-passport build", "T13", "Build a battery-passport solution for VW.", "REG-S01;REG-S03", window_end="2027-02-18")
dnp("D06", "VW", "BPO with German staff transfer", "T11", "Outsource finance or HR processes, taking over German staff.", "VW-S17", requires_staff_transfer=Y)
dnp("D07", "VW", "Infotainment and HMI engineering", "T10", "Infotainment and HMI engineering services for VW.", "VW-S13", subtheme="infotainment")
dnp("D08", "BMW", "SAP S/4HANA conversion", "T3", "SAP S/4HANA conversion services for BMW.", "BMW-S08")
dnp("D09", "BMW", "Vehicle software, ADAS, infotainment", "T10", "Vehicle software, ADAS or infotainment engineering for BMW.", "BMW-S10", pattern="P6")
dnp("D10", "BMW", "Infrastructure or storage outsourcing", "T9", "Infrastructure or storage outsourcing for BMW.", "BMW-S09")
dnp("D11", "BMW", "Offshore capacity or staff augmentation", "T5", "Offshore IT capacity or staff augmentation for BMW.", "")
dnp("D12", "BMW", "Building purchasing AI agents", "T1", "Build AI agents for BMW Purchasing.", "BMW-S07", subtheme="agent_build")
dnp("D13", "BMW", "China IT", "", "IT services for BMW in China.", "", unit="China")
dnp("D14", "BMW", "Battery-passport build", "T13", "Build a battery-passport solution for BMW.", "REG-S01;REG-S03", window_end="2027-02-18")
dnp("D15", "Mercedes", "Digital workplace or network", "T9", "Digital workplace and network services for Mercedes.", "MB-S07", subtheme="workplace")
dnp("D16", "Mercedes", "In-car AI assistant, MB.OS, MBUX", "T10", "In-car AI assistant or MB.OS development for Mercedes.", "MB-S12", subtheme="assistant", pattern="P6")
dnp("D17", "Mercedes", "Autonomous-driving software", "T10", "Autonomous-driving software for Mercedes.", "MB-S12", subtheme="ad", pattern="P6")
dnp("D18", "Mercedes", "BPO with German staff transfer", "T11", "Outsource Mercedes finance or HR processes, taking over German staff.", "MB-S09", requires_staff_transfer=Y)
dnp("D19", "Mercedes", "China IT", "", "IT services for Mercedes in China.", "", unit="China")
dnp("D20", "Mercedes", "Building a low-code AI platform", "T1", "Build a low-code AI automation platform for Mercedes.", "MB-S04", subtheme="platform_build", window_end="2026-05-12")
dnp("D21", "Mercedes", "Battery-passport build", "T13", "Build a battery-passport solution for Mercedes.", "REG-S01;REG-S03", window_end="2027-02-18")

# ---------------------------------------------------------------- capability match and what is incremental
CAPABILITY = {
    "M1": "CAP-13;CAP-14", "M2": "CAP-18;CAP-14", "M3": "CAP-12;CAP-14", "M4": "CAP-04", "M5": "CAP-03;CAP-15", "M6": "CAP-15",
    "B1": "CAP-10;CAP-18", "B2": "CAP-14;CAP-18", "B3": "CAP-16", "B4": "CAP-13", "B5": "CAP-04", "B6": "CAP-18;CAP-16",
    "V1": "CAP-18;CAP-14", "V2": "CAP-09;CAP-18", "V3": "CAP-03", "V4": "CAP-05;CAP-18;CAP-12", "V5": "CAP-13", "V6": "CAP-09;CAP-18",
    "V7": "CAP-16",
}
INCREMENTAL = {
    "M1": "Builds on: GO2Cloud, which already moved about half of the mainframe estate (Global Ordering). Adds: the remaining estate, test automation and knowledge capture. Why it matters: the exit is due in 2027, while staff who know the mainframe can leave in the exit window.",
    "M3": "Builds on: Capgemini's GO2Cloud and application-maintenance relationships at Mercedes. Adds: SAP wave capacity and an application-rationalisation factory. Why it matters: it helps Mercedes cut up to 60% of its applications after OneERP.",
    "M4": "Builds on: EE-PDM, the E/E product-data system Capgemini has maintained since 2008 (status after 2024 unverified). Adds: moving that data into PLM.AI and curating it for agentic development. Why it matters: PLM.AI's target of up to 30% faster development depends on clean E/E data.",
    "M5": "Builds on: the 2020 MBRDI application-development award. Adds: an AI-assisted development method and peak capacity. Why it matters: Mercedes is moving more software and AI work to India.",
    "B1": "Builds on: the ConnectedDrive backend and the connected-car analytics platform Capgemini runs. Adds: an agent layer for workshops, warranty and customers. Why it matters: in the agency model BMW owns the customer relationship, so after-sales revenue and data become BMW's own.",
    "B2": "Builds on: eAPM, which already scores about 5,200 BMW applications. Adds: the same inventory, cost and value tracking for AI apps and agents. Why it matters: the CIO wants each agentic project to pay back within about 12 months.",
    "B4": "Builds on: Capgemini's ConnectedDrive cloud work at BMW and its GO2Cloud method. Adds: throughput for BMW's own mainframe factory. Why it matters: later waves need more capacity than 7 applications in 6 months.",
    "V2": "Builds on: ONE.CRM, the Salesforce template Capgemini built with CARIAD, live in 10 markets. Adds: Agentforce agents for lead follow-up, service booking and warranty triage. Why it matters: VW must sell more EVs at lower cost, and Agentforce is already planned.",
    "V4": "Builds on: Bentley (digital transformation lead since June 2026) and XL2, the Audi SAP joint venture. Adds: the Bentley data, AI and manufacturing playbook for Audi and the Progressive brand group. Why it matters: one data and AI foundation across brands, inside VW's cost programme.",
    "V6": "Builds on: MAN's dx.one Salesforce programme. Adds: TRATON-wide CRM and AI customer insight on TRATON ONE OS data. Why it matters: one CRM stack across Scania, MAN and International.",
}
for row in ROWS:
    row["capability_ids"] = CAPABILITY.get(row["idea_id"], "")
    row["incremental"] = INCREMENTAL.get(row["idea_id"], "")
    if row["status"] == "scored" and row["idea_type"] in {"expansion", "bridge"}:
        assert row["incremental"], f"{row['idea_id']}: expansion idea needs an 'incremental' statement"

with open(OUT / "ideas.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(ROWS)
print("ideas.csv:", len(ROWS))
