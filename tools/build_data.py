"""Builds the research CSVs for the prototype from the research steps 2-17.

Every row is hand-curated from the step docs. Facts are written in our own words
(30 words or fewer), with a link and a date, never copied article text.
Run: python build_data.py <out_dir>
"""
import csv
import sys
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "data")
OUT.mkdir(parents=True, exist_ok=True)


def write(name, rows, cols):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            missing = set(r) - set(cols)
            assert not missing, (name, missing)
            w.writerow({c: r.get(c, "") for c in cols})
    print(f"{name}: {len(rows)} rows")


# --------------------------------------------------------------------------------------
# sources.csv  (evidence_id -> link). grade: A first-party/official or client-quoted
# vendor release; B reputable secondary or vendor-only; C indicative.
# --------------------------------------------------------------------------------------
S = []


def src(sid, title, publisher, date, url, grade, kind, step):
    S.append(dict(source_id=sid, title=title, publisher=publisher, date=date, url=url,
                  grade=grade, kind=kind, research_step=step))


# VW
src("S01", "Nine-month results 2026: urgent need for action", "Volkswagen Group", "2026-10-29",
    "https://www.volkswagen-group.com/en/press-releases/volkswagen-group-nine-month-results-underline-urgent-need-for-action-20799", "A", "company_release", 8)
src("S02", "Supervisory Board approves Future Plan 2030", "Volkswagen Group", "2026-09-03",
    "https://volkswagen-group.com/en/press-releases/supervisory-board-approves-future-plan-2030-a-strong-signal-for-volkswagen-group-20662", "A", "company_release", 8)
src("S03", "Volkswagen Group invests up to EUR 1bn in AI (EUR 4bn efficiency by 2035)", "Volkswagen Group", "2025-09-09",
    "https://www.volkswagen-group.com/en/press-releases/boosting-innovation-reshaping-mobility-volkswagen-group-invests-in-ai-19852", "A", "company_release", 8)
src("S04", "Annual Report 2025: Board of Management", "Volkswagen Group", "2026-03",
    "https://annualreport2025.volkswagen-group.com/to-our-shareholders/the-board-of-management.html", "A", "company_report", 17)
src("S05", "Brand Group Core appoints new leaders for key market and sales positions", "Volkswagen Newsroom", "2026-09",
    "https://www.volkswagen-newsroom.com/en/press-releases/brand-group-core-appoints-new-leaders-for-key-market-and-sales-positions-20657", "A", "company_release", 8)
src("S06", "More than 330,000 Volkswagen Group employees with Copilot", "Microsoft (quotes VW Head of Group Data and AI)", "2026-10-21",
    "https://news.microsoft.com/source/2026/10/21/microsoft-empowers-more-than-330000-volkswagen-group-employees-with-copilot/", "A", "vendor_with_client_quote", 17)
src("S07", "Volkswagen Group customer story (ONE.CRM, Agentforce plans)", "Salesforce", "2025-07",
    "https://www.salesforce.com/es/customer-stories/volkswagen-group/", "B", "vendor_only", 17)
src("S08", "Volkswagen Group and Capgemini drive large-scale CRM transformation (ONE.CRM)", "Capgemini", "2025-03",
    "https://www.capgemini.com/dk-en/news/client-stories/volkswagen-group-and-capgemini-drive-large-scale-crm-transformation-with-an-omnichannel-salesforce-platform/", "B", "vendor_only", 2)
src("S09", "VW will Engineering-Partner halbieren (citing Manager Magazin, 12 Nov 2026)", "Dr. Web", "2026-11-19",
    "https://www.drweb.de/vw-engineering-partner-halbieren/", "B", "trade_press", 17)
src("S10", "Volkswagen will Haelfte seiner Engineering-Partner streichen", "Elektroauto-News", "2026-11-17",
    "https://www.elektroauto-news.net/news/volkswagen-haelfte-engineering-partner-streichen", "B", "trade_press", 17)
src("S11", "Build, co-develop, partner, source: IZB 2026", "Volkswagen Group", "2026-10-28",
    "https://www.volkswagen-group.com/en/press-releases/build-co-develop-partner-source-volkswagen-group-brings-technical-development-procurement-and-its-supplier-ecosystem-closer-together-20797", "A", "company_release", 17)
src("S12", "Volkswagen Group and Accenture to form AI-driven engineering joint venture (IAV)", "Accenture", "2026-11-30",
    "https://newsroom.accenture.com/news/2026/volkswagen-group-and-accenture-to-form-ai-driven-engineering-joint-venture", "A", "vendor_with_client_quote", 8)
src("S13", "Major contract: Volkswagen Group relying on T Cloud (GPC 2.0)", "Deutsche Telekom", "2026-06-12",
    "https://www.telekom.com/en/newsroom/latest-updates/media-information/2026/06/major-contract-volkswagen-group-relying-on-t-cloud", "A", "vendor_with_client_quote", 8)
src("S14", "Volkswagen Group collaborates with AWS to transform production (DPP extended five years)", "Amazon / AWS", "2025-08-28",
    "https://press.aboutamazon.com/aws/2025/8/more-efficient-smarter-more-resilient-volkswagen-group-collaborates-with-aws-to-help-transform-production-for-the-age-of-ai", "A", "vendor_with_client_quote", 8)
src("S15", "Porsche sells MHP to Tata Consultancy Services", "Porsche Newsroom", "2026-08-24",
    "https://newsroom.porsche.com/en_AU/2026/company/porsche-mhp-sale-tata-consultancy-services-43126.html", "A", "company_release", 8)
src("S16", "MHP price and EUR 1.25bn five-year commitment", "Entrepreneur APAC", "2026-08-25",
    "https://apac.entrepreneur.com/?p=9863", "B", "trade_press", 8)
src("S17", "e.solutions selects HCLTech for next-generation infotainment", "HCLTech via PR Newswire", "2026-06-17",
    "https://www.prnewswire.com/de/pressemitteilungen/volkswagen-groups-esolutions-selects-hcltech-to-accelerate-innovation-for-next-generation-automotive-infotainment-and-connectivity-solutions-302803078.html", "A", "vendor_with_client_quote", 8)
src("S18", "VW reassigns CARIAD as coordinator of Rivian and Xpeng software", "electrive", "2025-10-06",
    "https://www.electrive.com/2025/10/06/vw-reassigns-cariad-as-coordinator-of-rivian-and-xpeng-software", "B", "trade_press", 8)
src("S19", "Capgemini supports Bentley Motors in its future digital strategy", "Capgemini (quotes Bentley)", "2026-06-29",
    "https://www.capgemini.com/news/press-releases/capgemini-supports-bentley-motors-in-the-acceleration-of-its-future-digital-strategy/", "A", "vendor_with_client_quote", 8)
src("S20", "Capgemini and Audi launch joint venture XL2", "Capgemini", "2020",
    "https://www.capgemini.com/us-en/news/capgemini-and-audi-launch-new-joint-venture-xl2/", "A", "vendor_with_client_quote", 8)
src("S21", "TRATON unifies truck software with TRATON ONE OS", "transport-online", "2026-04-01",
    "https://transport-online.de/news/digitale-revolution-traton-group-vereinheitlicht-lkw-software-178139.html", "B", "trade_press", 8)
src("S22", "Volkswagen Group Services: about us", "Volkswagen Group Services", "",
    "https://volkswagen-groupservices.com/en", "A", "company_web", 8)
src("S23", "Volkswagen workforce reduction of 50,000 (Future Plan)", "Fortune / AP", "2026-09-04",
    "https://fortune.com/2026/09/04/volkswagen-jumps-6-workforce-reduction-50000/", "B", "trade_press", 8)
src("S24", "Volkswagen Group outlook 2026", "Volkswagen Group", "2026-10-29",
    "https://www.volkswagen-group.com/en/outlook-16029?set_locale=true", "A", "company_report", 17)
src("S25", "Karsten Schnake succeeds Dirk Grosse-Loheide in procurement", "Volkswagen Group", "2025",
    "https://www.volkswagen-group.com/en/press-releases/change-at-volkswagen-procurement-karsten-schnake-succeeds-dirk-grosse-loheide-19901", "A", "company_release", 8)
src("S26", "VW Group Digital Solutions India consolidates tech operations", "Autocar Professional", "",
    "https://www.autocarpro.in/news/volkswagen-group-consolidates-indian-tech-operations-under-single-entity-128379", "B", "trade_press", 8)
# BMW
src("S30", "Agility, efficiency, AI-based innovations: BMW Group Capital Market Day 2026", "BMW Group", "2026-09-30",
    "https://newsroom.bmwgroup.com/global/agility-efficiency-ai-based-innovations-bmw-group-sets-course-for-greater-profitability-and-resilience", "A", "company_release", 9)
src("S31", "Alexander Buresch to head Financial Services; Franz Decker to lead BMW Group IT", "BMW Group", "",
    "https://www.press.bmwgroup.com/global/article/detail/T0450601EN/alexander-buresch-appointed-head-of-bmw-group-financial-services-franz-decker-to-lead-bmw-group-it", "A", "company_release", 9)
src("S32", "BMW CIO Decker: 10,000 developers at China speed (one-year self-financing rule)", "cio.de", "2026-02-18",
    "https://www.cio.de/article/4133808/bmw-cio-decker-so-bringt-er-10000-entwickler-auf-china-speed.html", "B", "trade_press", 9)
src("S33", "Generative AI in BMW Group Purchasing (AIconic)", "BMW Group", "2025-05-19",
    "https://www.press.bmwgroup.com/global/article/detail/T0450032EN", "A", "company_release", 17)
src("S34", "BMW Group and Mistral AI advance AI in crash simulation", "BMW Group", "2026-05-28",
    "https://www.press.bmwgroup.com/global/article/detail/T0458125EN/bmw-group-and-mistral-ai-advance-ai-in-crash-simulation", "A", "company_release", 17)
src("S35", "BMW direct sales in Europe launch mid-2027", "BMWBlog", "2026-10-01",
    "https://www.bmwblog.com/2026/10/01/bmw-direct-sales-europe-launch-mid-2027/", "B", "trade_press", 17)
src("S36", "BMW not closing dealerships in Germany; agency model pushed to 2028", "BMWBlog", "2026-11-12",
    "https://www.bmwblog.com/2026/11/12/bmw-not-closing-dealerships-germany-despite-financial-pressure/", "B", "trade_press", 17)
src("S37", "BMW plans to cut around 8,000 jobs", "Euronews", "2026-07-29",
    "https://www.euronews.com/2026/07/29/bmw-plans-to-cut-around-8000-jobs-in-major-cost-saving-drive", "B", "trade_press", 9)
src("S38", "BMW: growth up, managers down (AI EUR 200m for EUR 1.2bn value)", "Il Sole 24 Ore", "2026-09-30",
    "https://en.ilsole24ore.com/art/bmw-growth-up-managers-down-new-electric-cars-and-large-suvs-AJ0fuaVB", "B", "trade_press", 9)
src("S39", "BMW Group RISE with SAP migration factory", "SAP", "2024-08",
    "https://www.sap.com/australia/documents/2024/08/10ce939d-d07e-0010-bca6-c68f7e60039b.html", "A", "vendor_with_client_quote", 9)
src("S40", "Kyndryl and NetApp form strategic partnership (BMW storage)", "DigitalisationWorld", "",
    "https://digitalisationworld.com/news/62860/kyndryl-and-netapp-form-strategic-partnership", "B", "trade_press", 9)
src("S41", "LTTS wins five-year BMW Group infotainment deal", "ThePrint / ANI", "2022",
    "https://theprint.in/ani-press-releases/lt-technology-services-wins-5-year-deal-from-bmw-group-in-infotainment-domain/1105620", "B", "trade_press", 9)
src("S42", "BMW TechWorks Romania with NTT DATA", "BMW Group", "",
    "https://www.press.bmwgroup.com/global/article/detail/T0443580EN/bmw-techworks-romania-bmw-group-and-ntt-data-accelerate-digital-transformation-with-new-it-hub", "A", "company_release", 9)
src("S43", "BMW TechWorks India with Tata Technologies", "BMW Group", "",
    "https://www.press.bmwgroup.com/global/article/detail/T0445452EN/bmw-group-and-tata-technologies-establish-bmw-techworks-india", "A", "company_release", 9)
src("S44", "AWS re:Invent 2025 INV212: BMW mainframe factory, 7 apps in 6 months", "DEV Community summary", "2025-12",
    "https://dev.to/kazuya_dev/aws-reinvent-2025-migrate-modernize-and-move-your-business-into-the-ai-era-inv212-1lpm", "B", "trade_press", 9)
src("S45", "Premium OEM provides global vehicle-backend connectivity via cloud (ConnectedDrive)", "Capgemini", "2025-04",
    "https://www.capgemini.com/news/client-stories/premium-oem-provides-global-vehicle-backend-connectivity-via-cloud-based-platform/", "B", "vendor_only", 17)
src("S46", "Connected-car analytics platform client story", "Capgemini", "2026-02-13",
    "https://www.capgemini.com/us-en/wp-json/wp/v2/client-story/758888", "B", "vendor_only", 9)
src("S47", "Supporting automotive dealers in after-sales for connected cars (ISPI Next)", "Capgemini", "",
    "https://www.capgemini.com/es-es/noticias/casos-de-exito/supporting-automotive-dealers-in-after-sales-for-connected-cars/", "B", "vendor_only", 9)
src("S48", "In-depth application assessment facilitates cloud transformation (eAPM, ~5,200 apps)", "Capgemini", "2022",
    "https://www.capgemini.com/gb-en/news/client-stories/in-depth-application-assessment-facilitates-cloud-transformation-for-leading-oem/", "B", "vendor_only", 2)
src("S49", "Process mining optimizes the automotive customer experience (IT service desk)", "Capgemini", "",
    "https://www.capgemini.com/pt-en/news/client-stories/process-mining-optimizes-the-automotive-customer-experience", "B", "vendor_only", 2)
src("S50", "BMW Group partners with Dassault Systemes (3DEXPERIENCE)", "Dassault Systemes", "2024-02",
    "https://www.3ds.com/newsroom/press-releases/bmw-group-partners-dassault-systemes-bring-3dexperience-platform-its-future-engineering-platform", "A", "vendor_with_client_quote", 9)
src("S51", "Agentic AI at the BMW Group", "BMW Group", "2026-05-22",
    "https://www.bmwgroup.com/en/news/allgemein/2026/agentic-AI.html", "A", "company_web", 9)
src("S52", "BMW intelligent personal assistant expanded with Amazon Alexa+", "BMW Group", "",
    "https://www.press.bmwgroup.com/global/article/detail/T0454477EN/a-milestone-for-human-vehicle-interaction-bmw-intelligent-personal-assistant-expanded-to-include-amazon-alexa-technology", "A", "company_release", 9)
src("S53", "BMW Group IT and software hubs", "BMW Group", "2025-06",
    "https://www.bmwgroup.com/en/news/general/2025/it-and-software-hubs.html", "A", "company_web", 9)
# Mercedes
src("S60", "Neuer CIO der Mercedes-Benz Group wird Jonas von Malottki", "cio.de", "2026-08-06",
    "https://www.cio.de/article/4206027/neuer-cio-der-mercedes-benz-group-wird-jonas-von-malottki.html", "B", "trade_press", 17)
src("S61", "Mercedes holt neuen IT-Chef aus Japan", "Stuttgarter Zeitung", "2026-08-06",
    "https://www.stuttgarter-zeitung.de/wirtschaft/stuttgarter-autohersteller-mercedes-holt-neuen-it-chef-aus-japan-79364051.html", "B", "trade_press", 17)
src("S62", "Mercedes-Benz CIO Katrin Lehmann wirft das Handtuch", "cio.de", "2026-07-13",
    "https://www.cio.de/article/4195932/mercedes-benz-cio-katrin-lehmann-wirft-das-handtuch.html", "B", "trade_press", 17)
src("S63", "Mercedes-Benz CIO bekommt mit Britta Seeger eine neue Chefin (Bertha: mainframe 2027, cloud 2032)", "cio.de", "2026-06",
    "https://www.cio.de/article/4182264/mercedes-benz-cio-bekommt-mit-britta-seeger-eine-neue-chefin.html", "B", "trade_press", 10)
src("S64", "Britta Seeger: Board of Management, People and Enterprise Tech", "Mercedes-Benz Group", "",
    "https://group.mercedes-benz.com/company/corporate-governance/board-of-management/seeger/", "A", "company_web", 17)
src("S65", "Global roll-out of Microsoft 365 Copilot", "Mercedes-Benz Group", "2026-03-03",
    "https://group.mercedes-benz.com/technology/digitalisation/artificial-intelligence/ai-digital-workplace.html", "A", "company_web", 17)
src("S66", "AI automation with n8n", "Mercedes-Benz Group", "2026-05-12",
    "https://group.mercedes-benz.com/technology/digitalisation/artificial-intelligence/ai-automation.html", "A", "company_web", 10)
src("S67", "PLM.AI: AI-native product lifecycle backbone", "Mercedes-Benz Group", "2026-10-16",
    "https://group.mercedes-benz.com/technology/digitalisation/artificial-intelligence/plm-ai.html", "A", "company_web", 17)
src("S68", "HCLTech wins USD 1.14bn deal from European firm", "The Next Web", "2026-07-03",
    "https://thenextweb.com/news/hcltech-wins-1-14-billion-deal-european-firm", "B", "trade_press", 10)
src("S69", "HCLTech USD 1.14bn AI deal displaces Infosys (Infosys USD 3.2bn since Dec 2020)", "Outsource Accelerator", "2026-07-05",
    "https://news.outsourceaccelerator.com/hcltech-114bn-ai-deal/", "B", "trade_press", 10)
src("S70", "Mercedes-Benz Transform case study (OneERP in nine months; mainframe with AWS Transform)", "AWS (quotes Mercedes-Benz)", "2026-11-17",
    "https://aws.amazon.com/solutions/case-studies/mercedes-benz-transform-case-study", "A", "vendor_with_client_quote", 10)
src("S71", "Capgemini chosen to accelerate software development with cloud transformation (EE-PDM to 2024)", "Capgemini", "2021-07-29",
    "https://www.capgemini.com/news/press-releases/capgemini-chosen-to-accelerate-software-development-with-cloud-transformation-by-a-leading-german-automotive-manufacturer/", "B", "vendor_only", 17)
src("S72", "Capgemini selected by MBRDI for delivery transformation (ADM, five years)", "Capgemini", "2020-09-23",
    "https://www.capgemini.com/news/press-releases/capgemini-selected-as-a-leading-partner-for-delivery-transformation-and-operational-excellence-by-leading-german-auto-manufacturer/", "B", "vendor_only", 17)
src("S73", "Capgemini extends big-data collaboration for automated driving", "Capgemini", "2022",
    "https://www.capgemini.com/dk-en/news/press-releases/capgemini-extends-its-collaboration-on-big-data-for-automated-driving-with-german-car-manufacturer/", "B", "vendor_only", 17)
src("S74", "Capgemini at AWS re:Invent: Mercedes-Benz Global Ordering mainframe to AWS (GO2Cloud)", "Capgemini", "2025-12",
    "https://www.capgemini.com/us-en/news/events/aws-reinvent/", "B", "vendor_only", 2)
src("S75", "Mercedes-Benz steps up workforce restructuring with fresh voluntary exit programme", "People Matters", "2026-11-20",
    "https://www.peoplematters.in/news/strategic-hr/mercedes-benz-steps-up-workforce-restructuring-with-fresh-voluntary-exit-programme-53612", "B", "trade_press", 10)
src("S76", "Mercedes-Benz Group outlook (guidance cut, Oct 2026)", "Mercedes-Benz Group", "2026-10-29",
    "https://group.mercedes-benz.com/investors/share/outlook/", "A", "company_report", 10)
src("S77", "AI at Mercedes-Benz (MBUX, MB.OS, partners)", "Mercedes-Benz Group", "2026-09",
    "https://group.mercedes-benz.com/technology/digitalisation/artificial-intelligence/ai-at-mercedes-benz.html", "A", "company_web", 10)
src("S78", "There is India in every single Mercedes, says Ola Kallenius", "Autocar Professional", "2026-11-04",
    "https://www.autocarpro.in/news/exclusive-there-is-india-in-every-single-mercedes-says-ola-kallenius-135714?amp=1", "B", "trade_press", 10)
# Regulation, market, Capgemini
src("S80", "Batteries: battery passport from 18 February 2027", "European Commission", "",
    "https://single-market-economy.ec.europa.eu/batteries_en", "A", "regulator", 6)
src("S81", "Battery passport becomes mandatory 18 February 2027 (Catena-X tools)", "Environment+Energy Leader", "2026",
    "https://environmentenergyleader.com/stories/battery-passport-becomes-mandatory-february-18-2027,142747", "B", "trade_press", 6)
src("S82", "AI Act implementation timeline under the AI Omnibus (Annex III from 2 Dec 2027)", "Future of Privacy Forum", "2026-07",
    "https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus", "B", "trade_press", 6)
src("S83", "68% of automotive organizations use or pilot agentic AI; 5% report mature AI governance", "Capgemini Research Institute", "2026-10-12",
    "https://www.capgemini.com/in-en/news/press-releases/68-of-automotive-organizations-use-or-pilot-agentic-ai-for-product-development-but-only-5-report-mature-ai-governance-2/", "A", "company_release", 17)
src("S84", "EU-US trade deal (15% ceiling on EU cars)", "European Commission", "2026-06",
    "https://commission.europa.eu/topics/trade/eu-us-trade-deal_en", "A", "regulator", 17)
src("S85", "Mainframe modernisation with AWS Transform (16,000 mainframe specialists)", "Capgemini", "2025",
    "https://www.capgemini.com/us-en/wp-json/wp/v2/posts/765819", "B", "vendor_only", 2)
src("S86", "Capgemini automotive: Laurence Noel, Global Head of Automotive (Paris Motor Show 2026)", "Capgemini", "2026-10",
    "https://www.capgemini.com/in-en/news/events/paris-motor-show-2026/", "A", "company_web", 17)

SOURCE_COLS = ["source_id", "title", "publisher", "date", "url", "grade", "kind", "research_step"]
write("sources.csv", S, SOURCE_COLS)
SRC = {s["source_id"]: s for s in S}

# --------------------------------------------------------------------------------------
# themes.csv and gap_matrix.csv (step 11)
# --------------------------------------------------------------------------------------
THEMES = [
    ("T1", "AI estate operations and governance"), ("T2", "Legacy and mainframe exit"),
    ("T3", "ERP and SAP"), ("T4", "Engineering data and AI"), ("T5", "Engineering services capacity"),
    ("T6", "Connected vehicle and after-sales"), ("T7", "Sales, CRM, agency model"),
    ("T8", "Production and factory AI"), ("T9", "Run services (infrastructure, workplace, application support)"),
    ("T10", "SDV and in-vehicle software"), ("T11", "Shared services and admin processes"),
    ("T12", "Data platforms and sovereign cloud"), ("T13", "Battery and sustainability data (compliance)"),
]
write("themes.csv", [dict(theme_id=t, name=n) for t, n in THEMES], ["theme_id", "name"])

G = []


def cell(acct, th, need, presence, access, note):
    G.append(dict(account=acct, theme_id=th, need=need, presence=presence, access=access, note=note))


cell("VW", "T1", "High", "Absent", "Open", "330k Copilot users, 26k agents active in a month, 1,200+ AI apps, EUR 4bn target; no SI named for governance")
cell("VW", "T2", "High", "Absent", "Contested", "Mainframe is one of five platforms; GPC 2.0 migrations; CGI and T-Systems")
cell("VW", "T3", "Medium", "Adjacent", "Contested", "In-house S/4 Transformation Factory with Natuvion; XL2 (Audi SAP)")
cell("VW", "T4", "High", "Absent", "Contested", "Dassault AI engineering environment; CGI MARV1N; Accenture-IAV")
cell("VW", "T5", "High", "Absent", "Contested", "About 20 tenders Dec 2026; providers to be halved; Accenture-IAV")
cell("VW", "T6", "Medium", "Adjacent", "Open", "Scorpion after-sales analytics; ONE.CRM next door")
cell("VW", "T7", "High", "Named", "Open", "ONE.CRM; BEV orders +39%; new sales board from 1 Oct 2026")
cell("VW", "T8", "Medium", "Adjacent", "Contested", "DPP and Genius on AWS; Bentley manufacturing systems (Capgemini)")
cell("VW", "T9", "Low", "Absent", "Locked", "T-Systems GPC 2.0; AWS DPP to about 2030")
cell("VW", "T10", "High", "Absent", "Locked", "Rivian (RV Tech), Xpeng CEA, CARIAD integrator")
cell("VW", "T11", "Medium", "Absent", "Contested", "VW Group Services 13,500+; EUR 31bn programme; captive preference")
cell("VW", "T12", "Medium", "Absent", "Contested", "Fabric data foundation; GPC 2.0 sovereignty")
cell("VW", "T13", "Low", "Absent", "Contested", "Battery passport served by Catena-X ecosystem tools")
cell("BMW", "T1", "High", "Adjacent", "Open", "12-month payback rule, EUR 1.2bn value by 2028; Capgemini runs eAPM (~5,200 apps)")
cell("BMW", "T2", "Medium", "Adjacent", "Contested", "AWS Transform factory (7 apps in 6 months), AWS ProServe and hubs")
cell("BMW", "T3", "Medium", "Absent", "Locked", "SAP runs BMW's RISE migration factory")
cell("BMW", "T4", "High", "Adjacent", "Contested", "3DEXPERIENCE for 17k users, Mistral; Capgemini effectivity control")
cell("BMW", "T5", "Medium", "Absent", "Contested", "8,000 cuts mostly admin and development; JV hubs")
cell("BMW", "T6", "High", "Named", "Open", "ConnectedDrive backend, analytics platform (Feb 2026), ISPI Next")
cell("BMW", "T7", "High", "Adjacent", "Open", "Agency model first markets mid-2027 (Germany Jul 2028), AI backbone; SI unknown")
cell("BMW", "T8", "Medium", "Adjacent", "Contested", "iFACTORY, Physical AI centre; Capgemini IoT distribution tracking")
cell("BMW", "T9", "Low", "Absent", "Locked", "Kyndryl/NetApp storage; JV hubs")
cell("BMW", "T10", "High", "Absent", "Locked", "Qualcomm, Momenta, Alexa+, LTTS")
cell("BMW", "T11", "High", "Adjacent", "Contested", "20% management cut using AI by mid-2027; Capgemini process mining; IBM and NTT DATA")
cell("BMW", "T12", "Medium", "Adjacent", "Contested", "Cloud Data Hub 20+ PB; AWS ProServe")
cell("BMW", "T13", "Low", "Absent", "Contested", "Battery passport served by Catena-X ecosystem tools")
cell("Mercedes", "T1", "Medium", "Absent", "Contested", "n8n self-hosted, Copilot for all, Direct Chat; strong internal AI unit")
cell("Mercedes", "T2", "High", "Named", "Open", "Bertha mainframe exit 2027; GO2Cloud moved about half the estate")
cell("Mercedes", "T3", "High", "Absent", "Contested", "RISE on AWS waves after OneERP; applications cut by up to 60%")
cell("Mercedes", "T4", "High", "Named", "Contested", "EE-PDM (status after 2024 to verify), PLM.AI with CONTACT and Siemens; MBRDI")
cell("Mercedes", "T5", "Medium", "Named", "Contested", "MBRDI ADM award Sep 2020 (five years); captive grows")
cell("Mercedes", "T6", "Medium", "Absent", "Open", "No after-sales AI SI visible")
cell("Mercedes", "T7", "Medium", "Absent", "Contested", "Gemini virtual assistant; Microsoft")
cell("Mercedes", "T8", "Medium", "Absent", "Contested", "MO360 on Azure, Celonis, NVIDIA")
cell("Mercedes", "T9", "High", "Absent", "Contested", "HCLTech workplace locked to 2031; Infosys application scope about 2028")
cell("Mercedes", "T10", "High", "Absent", "Locked", "MB.OS with Google, NVIDIA, MBRDI")
cell("Mercedes", "T11", "Medium", "Absent", "Contested", "Exit wave Dec 2026-Sep 2027; job guarantee to 2034")
cell("Mercedes", "T12", "Medium", "Absent", "Contested", "Cloud by 2032; Azure and AWS")
cell("Mercedes", "T13", "Low", "Absent", "Contested", "Battery passport served by Catena-X ecosystem tools")
write("gap_matrix.csv", G, ["account", "theme_id", "need", "presence", "access", "note"])

# --------------------------------------------------------------------------------------
# signals.csv  (provenance per step 15). fact <= 30 words, own words.
# type: leadership | strategy | contract | platform | workforce | results | tender |
#       hiring | regulation | peer
# --------------------------------------------------------------------------------------
SIG = []


def sig(sid, account, typ, event_date, fact, source_id, themes, deadline="", unit="",
        corroborated_by="", opens_partner_model="", note=""):
    assert len(fact.split()) <= 30, (sid, len(fact.split()))
    assert source_id in SRC, sid
    if corroborated_by:
        assert corroborated_by in SRC, sid
    SIG.append(dict(signal_id=sid, account=account, unit=unit, type=typ, event_date=event_date,
                    deadline=deadline, fact=fact, source_id=source_id, corroborated_by=corroborated_by,
                    themes=themes, opens_partner_model=opens_partner_model, captured_date="2026-12-05",
                    review_status="accepted", note=note))


# VW
sig("VW-S01", "VW", "results", "2026-10-29", "Nine-month operating result fell to about EUR 0.1bn; 2026 margin guidance cut to up to 1%; CFO calls for quick, decisive action.", "S01", "T11;T1")
sig("VW-S02", "VW", "strategy", "2026-09-03", "Future Plan 2030 approved: about EUR 31bn cost programme, about 50,000 job cuts, capex plus R&D cut to EUR 135bn for 2027-2031.", "S02", "T11;T5;T9", deadline="2027-03-31", note="Capex and R&D items go to the Supervisory Board in Planning Round 75 (late 2026 or early 2027)")
sig("VW-S03", "VW", "strategy", "2025-09-09", "VW will invest up to EUR 1bn in AI by 2030 and expects up to EUR 4bn of efficiency gains by 2035; 1,200+ AI applications live.", "S03", "T1")
sig("VW-S04", "VW", "leadership", "2026-10-01", "New VW brand board member for Sales, Marketing and After Sales (M. Jahn) and new sales leaders at Audi and Skoda from 1 Oct 2026.", "S05", "T7;T6")
sig("VW-S05", "VW", "platform", "2026-10-21", "330,000+ VW Group employees have Copilot; more than 26,000 agents were active across the Group in the past month (Microsoft figures).", "S06", "T1")
sig("VW-S06", "VW", "platform", "2025-07", "ONE.CRM runs in 10 European markets with after-sales at retail level in 52 countries; VW plans to add Salesforce Agentforce agents.", "S07", "T7;T6")
sig("VW-S07", "VW", "tender", "2026-11-12", "VW is re-awarding over 80% of its engineering volume in about 20 tenders by December and aims to roughly halve its engineering providers.", "S09", "T5;T4", deadline="2026-12-31", note="Manager Magazin report carried by two outlets; one underlying source")
sig("VW-S08", "VW", "strategy", "2026-10-28", "VW brings technical development, procurement and suppliers closer under 'build, co-develop, partner, source' (IZB 2026), resetting how engineering work is sourced.", "S11", "T5;T4", deadline="2027-02-28")
sig("VW-S09", "VW", "contract", "2026-11-30", "VW and Accenture form an AI-driven engineering joint venture; Accenture takes 70% of IAV.", "S12", "T5;T4")
sig("VW-S10", "VW", "contract", "2026-06-12", "VW Group relies on Deutsche Telekom's T Cloud (GPC 2.0) for its sovereign private cloud; workloads migrate onto it.", "S13", "T12;T9;T2")
sig("VW-S11", "VW", "contract", "2025-08-28", "AWS Digital Production Platform contract extended by five years (to about 2030).", "S14", "T8;T9;T12")
sig("VW-S12", "VW", "contract", "2026-08-24", "Porsche sold MHP to TCS; TCS committed about EUR 1.25bn over five years for Porsche IT and AI (to about 2031).", "S15", "T9;T11;T1", unit="Porsche", corroborated_by="S16")
sig("VW-S13", "VW", "contract", "2026-06-17", "VW's e.solutions selected HCLTech in a multi-year deal for next-generation infotainment and connectivity.", "S17", "T10")
sig("VW-S14", "VW", "platform", "2025-10-06", "CARIAD reassigned as coordinator of the Rivian (RV Tech JV) and Xpeng software architectures for VW vehicles.", "S18", "T10")
sig("VW-S15", "VW", "contract", "2026-06-29", "Bentley named Capgemini its digital transformation lead: manufacturing systems at Crewe, back-office integration and a data and AI foundation.", "S19", "T8;T11;T12", unit="Bentley")
sig("VW-S16", "VW", "platform", "2026-04-01", "TRATON unifies truck software on TRATON ONE OS with Applied Intuition across Scania, MAN and International.", "S21", "T10;T6;T7", unit="TRATON")
sig("VW-S17", "VW", "workforce", "2026-09-04", "Future Plan adds about 50,000 job cuts in Germany, negotiated with works councils; exits run through agreements, not transfers.", "S23", "T11")
sig("VW-S18", "VW", "results", "2026-10-29", "European order intake up 4% and BEV orders up 39% in the first nine months of 2026.", "S01", "T7")
# BMW
sig("BMW-S01", "BMW", "strategy", "2026-09-30", "Capital Market Day: 20% fewer divisions and managers by mid-2027 using AI; further measures to be decided by spring 2027.", "S30", "T11;T1", deadline="2027-04-30")
sig("BMW-S02", "BMW", "strategy", "2026-09-30", "New European agency sales model for the BMW brand from mid-2027 on one customer-data base, with AI as its backbone.", "S30", "T7;T6", deadline="2027-06-30")
sig("BMW-S03", "BMW", "strategy", "2026-11-12", "Agency model starts in first European markets mid-2027; Germany moves to 1 Jul 2028 because BMW needs more time for processes and IT.", "S36", "T7;T6", deadline="2028-07-01", corroborated_by="S35")
sig("BMW-S04", "BMW", "strategy", "2026-02-18", "CIO F. Decker: agentic AI projects must self-finance within about a year.", "S32", "T1")
sig("BMW-S05", "BMW", "workforce", "2026-07-29", "About 8,000 voluntary job cuts, mostly in administration and development, from Oct 2026 to end-2027.", "S37", "T11;T5", deadline="2027-12-31")
sig("BMW-S06", "BMW", "platform", "2026-05-28", "Mistral AI trains domain models on over a petabyte of BMW crash-simulation data; CIO Decker quoted.", "S34", "T4")
sig("BMW-S07", "BMW", "platform", "2025-05-19", "AIconic, BMW Purchasing's central AI access point built with BMW TechWorks Romania, has 1,800+ active users and 10 agents.", "S33", "T1")
sig("BMW-S08", "BMW", "contract", "2024-08", "SAP's own delivery centre runs BMW's RISE with SAP migration factory.", "S39", "T3")
sig("BMW-S09", "BMW", "contract", "2024", "Kyndryl is lead integrator with NetApp for BMW storage infrastructure across 17 countries.", "S40", "T9")
sig("BMW-S10", "BMW", "contract", "2022", "LTTS won a five-year BMW infotainment engineering deal (to about Aug 2027); Qualcomm, Momenta and Alexa+ hold in-vehicle platforms.", "S41", "T10", corroborated_by="S52")
sig("BMW-S11", "BMW", "platform", "2025-12", "BMW runs its own AWS Transform mainframe factory with AWS ProServe and its hubs: 7 applications in 6 months.", "S44", "T2")
sig("BMW-S12", "BMW", "leadership", "2025", "Former CIO A. Buresch now heads BMW Financial Services; F. Decker leads Group IT.", "S31", "T1;T7")
sig("BMW-S13", "BMW", "platform", "2024-02", "3DEXPERIENCE chosen as BMW's future engineering platform for about 17,000 users.", "S50", "T4")
sig("BMW-S14", "BMW", "platform", "2026-05-22", "BMW runs multi-agent systems in purchasing and production on a self-service AI platform.", "S51", "T1")
sig("BMW-S15", "BMW", "strategy", "2026-09-30", "Press: about EUR 200m of AI investment in 2026-27 for about EUR 1.2bn of value by 2028 (not in BMW's release).", "S38", "T1;T11")
# Mercedes
sig("MB-S01", "Mercedes", "leadership", "2026-10-01", "Jonas von Malottki became CIO on 1 Oct 2026 (ex-CIO Mitsubishi Fuso); first 100 days run to early January 2027.", "S60", "T1;T2;T3;T9", corroborated_by="S61")
sig("MB-S02", "Mercedes", "strategy", "2026-06", "IT moved under board member B. Seeger; Project Bertha targets mainframe exit by 2027 and cloud by 2032.", "S63", "T2;T12", deadline="2027-12-31")
sig("MB-S03", "Mercedes", "platform", "2026-11-17", "Remaining mainframe applications move to AWS with agentic AI (AWS Transform); OneERP moved in nine months; applications to be cut by up to 60%.", "S70", "T2;T3")
sig("MB-S04", "Mercedes", "platform", "2026-05-12", "Mercedes chose and self-hosts the n8n platform for AI automation by employees.", "S66", "T1")
sig("MB-S05", "Mercedes", "platform", "2026-03-03", "Microsoft 365 Copilot rolled out to all employees in administrative and production-related areas at digital workplaces (no user count published).", "S65", "T1;T9")
sig("MB-S06", "Mercedes", "platform", "2026-10-16", "PLM.AI: about EUR 500m AI-native product-lifecycle backbone with CONTACT Software and Siemens; up to 30% faster development; CTO J. Burzer owns it.", "S67", "T4")
sig("MB-S07", "Mercedes", "contract", "2026-07-03", "HCLTech deal of USD 1.14bn for digital workplace and network, Jul 2026 to Dec 2031 (client named by media).", "S68", "T9", corroborated_by="S69")
sig("MB-S08", "Mercedes", "contract", "2026-07-05", "Infosys' eight-year USD 3.2bn contract from Dec 2020 ends about 2028; its workplace scope already moved to HCLTech.", "S69", "T9", deadline="2028-12-31")
sig("MB-S09", "Mercedes", "workforce", "2026-11-20", "New voluntary exit programme Dec 2026 to Sep 2027; German job guarantee to end-2034 means voluntary exits only.", "S75", "T11", deadline="2027-09-30")
sig("MB-S10", "Mercedes", "leadership", "2026-07-13", "CIO Katrin Lehmann left Mercedes-Benz at her own request on 1 Sep 2026.", "S62", "T1;T2")
sig("MB-S11", "Mercedes", "contract", "2020-09-23", "MBRDI picked Capgemini for application development and maintenance in Sep 2020 for five years; no renewal is public.", "S72", "T5")
sig("MB-S12", "Mercedes", "platform", "2026-09", "In-car AI (MBUX, MB.OS) runs with Google, Microsoft and NVIDIA plus MBRDI; automated driving with NVIDIA and in-house teams.", "S77", "T10")
sig("MB-S13", "Mercedes", "hiring", "2026-11-04", "Mercedes grows India's role in software and AI; MBRDI is the captive engineering and IT hub.", "S78", "T5;T4")
sig("MB-S14", "Mercedes", "results", "2026-10-29", "Mercedes cut its 2026 outlook in October 2026.", "S76", "T11")
# Regulation and market (account-agnostic)
sig("REG-S01", "All", "regulation", "2023-07", "EU battery passport is mandatory for EV batteries placed on the market from 18 Feb 2027; date not postponed.", "S80", "T13", deadline="2027-02-18")
sig("REG-S02", "All", "regulation", "2026-07-24", "AI Act high-risk duties for Annex III systems apply from 2 Dec 2027 after the AI Omnibus.", "S82", "T1", deadline="2027-12-02")
sig("REG-S03", "All", "peer", "2026", "Certified battery-passport tools already exist on Catena-X (Siemens, T-Systems, Path.Era); all three OEMs are Catena-X founders.", "S81", "T13")
sig("MKT-S01", "All", "peer", "2026-10-12", "Capgemini Research Institute: 68% of automotive organisations use or pilot agentic AI in product development; only 5% report mature AI governance.", "S83", "T1;T4")
sig("MKT-S02", "All", "regulation", "2026-06-16", "US tariff on EU cars capped at 15% after the EU approved its side of the trade deal in June 2026.", "S84", "T11")

SIG_COLS = ["signal_id", "account", "unit", "type", "event_date", "deadline", "fact", "source_id",
            "corroborated_by", "themes", "opens_partner_model", "captured_date", "review_status", "note"]
write("signals.csv", SIG, SIG_COLS)
SIGS = {s["signal_id"]: s for s in SIG}

# --------------------------------------------------------------------------------------
# proofs.csv  (Capgemini proof at the accounts, step 2 / 17)
# vehicle_status: current | unverified | lapsed  (is there a live contract vehicle?)
# --------------------------------------------------------------------------------------
PR = []


def proof(pid, account, theme, unit, what, level, date, vehicle_status, source_id):
    PR.append(dict(proof_id=pid, account=account, theme_id=theme, unit=unit, what=what,
                   level=level, proof_date=date, vehicle_status=vehicle_status, source_id=source_id))


proof("PF-VW-01", "VW", "T7", "", "ONE.CRM: Capgemini was strategic consulting and implementation partner for VW's global Salesforce CRM template (built with CARIAD).", "named", "2025-03", "unverified", "S08")
proof("PF-VW-02", "VW", "T8", "Bentley", "Bentley digital transformation lead: Crewe manufacturing systems, back office, data and AI foundation.", "named", "2026-06-29", "current", "S19")
proof("PF-VW-03", "VW", "T3", "Audi", "XL2, the Audi-Capgemini joint venture for SAP S/4HANA and cloud services.", "named", "2020", "current", "S20")
proof("PF-VW-04", "VW", "T7", "TRATON", "MAN dx.one Salesforce programme (shown at Dreamforce 2025).", "adjacent", "2025-10", "unverified", "S08")
proof("PF-BMW-01", "BMW", "T6", "", "ConnectedDrive vehicle-connectivity platform on AWS: Capgemini designed it and is the single development and operations supplier, 24/7.", "named", "2025-04", "current", "S45")
proof("PF-BMW-02", "BMW", "T6", "", "Cloud-native connected-car analytics platform.", "named", "2026-02-13", "current", "S46")
proof("PF-BMW-03", "BMW", "T6", "", "ISPI Next dealer after-sales IT service desk (Germany, Poland, China).", "named", "", "unverified", "S47")
proof("PF-BMW-04", "BMW", "T1", "", "eAPM cloud assessment of about 5,200 applications with about 1,300 application managers.", "adjacent", "2022", "current", "S48")
proof("PF-BMW-05", "BMW", "T11", "", "Process mining for the IT User Care Center; complaints cut by 53%.", "adjacent", "", "unverified", "S49")
proof("PF-MB-01", "Mercedes", "T2", "", "GO2Cloud: Global Ordering (about 5m lines of Java/COBOL, about half the mainframe estate) moved to AWS with gen AI; shown at re:Invent 2025.", "named", "2025-12", "current", "S74")
proof("PF-MB-02", "Mercedes", "T4", "", "Automated-driving big-data platform, developed and run since 2019, extended 2022.", "named", "2022", "current", "S73")
proof("PF-MB-03", "Mercedes", "T4", "", "EE-PDM: Capgemini maintained the E/E product data system since 2008; last public extension ran to 2024.", "named", "2021-07-29", "unverified", "S71")
proof("PF-MB-04", "Mercedes", "T5", "", "MBRDI application development and maintenance award, Sep 2020, five years; renewal not public.", "named", "2020-09-23", "lapsed", "S72")
proof("PF-GEN-01", "All", "T2", "", "Mainframe modernisation with AWS Transform, backed by 16,000 mainframe specialists.", "elsewhere", "2025", "", "S85")
write("proofs.csv", PR, ["proof_id", "account", "theme_id", "unit", "what", "level", "proof_date", "vehicle_status", "source_id"])

# --------------------------------------------------------------------------------------
# incumbents.csv (locks)   lock_type: contract | platform_choice | platform_self_delivery
# --------------------------------------------------------------------------------------
INC = []


def inc(iid, account, theme, subtheme, unit, holder, lock_type, contract_end, scope, evidence, reopen):
    INC.append(dict(incumbent_id=iid, account=account, theme_id=theme, subtheme=subtheme, unit=unit, holder=holder,
                    lock_type=lock_type, contract_end=contract_end, scope=scope, evidence_signal_ids=evidence,
                    reopen_watch=reopen))


inc("I-VW-01", "VW", "T10", "sdv", "", "Rivian (RV Tech JV) and Xpeng; CARIAD integrates", "platform_choice", "2030-12-31", "SDV, zonal E/E architecture, vehicle OS", "VW-S14", "Next E/E architecture generation (end of decade)")
inc("I-VW-02", "VW", "", "", "Porsche", "TCS with MHP (EUR 1.25bn over five years)", "contract", "2031-08-31", "Porsche IT and AI transformation", "VW-S12", "About 2031-08")
inc("I-VW-03", "VW", "T12", "private_cloud", "", "T-Systems (GPC 2.0); AWS DPP extended to about 2030", "contract", "2030-08-31", "Private cloud build, hosting and factory cloud", "VW-S10;VW-S11", "About 2030-08 (DPP)")
inc("I-VW-04", "VW", "T10", "infotainment", "", "HCLTech with e.solutions", "contract", "2030-06-30", "Infotainment and HMI engineering", "VW-S13", "About 2030")
inc("I-BMW-01", "BMW", "T3", "", "", "SAP (Solution Delivery Center runs the RISE migration factory)", "platform_self_delivery", "", "SAP S/4HANA conversion", "BMW-S08", "If SAP or BMW name SI partners for later waves")
inc("I-BMW-02", "BMW", "T10", "", "", "Qualcomm, Momenta, Alexa+; LTTS to about 2027-08", "platform_choice", "", "Vehicle software, ADAS, infotainment", "BMW-S10", "2027-08 (LTTS term)")
inc("I-BMW-03", "BMW", "T9", "", "", "Kyndryl lead integrator with NetApp", "contract", "", "Infrastructure and storage outsourcing", "BMW-S09", "Contract end unknown")
inc("I-MB-01", "Mercedes", "T9", "workplace", "", "HCLTech (USD 1.14bn, Jul 2026 to Dec 2031, +5-year option)", "contract", "2031-12-31", "Digital workplace and network", "MB-S07", "Watch from 2029-12")
inc("I-MB-02", "Mercedes", "T10", "", "", "Google, Microsoft, NVIDIA; MBRDI", "platform_choice", "", "In-car AI, MB.OS, MBUX, automated driving", "MB-S12", "Next MB.OS generation")
inc("I-MB-03", "Mercedes", "T9", "app_support", "", "Infosys (eight-year contract from Dec 2020)", "contract", "2028-12-31", "Application support and maintenance", "MB-S08", "Re-tender about 2028 (idea M6)")
inc("I-MB-04", "Mercedes", "T3", "", "", "SAP and AWS (RISE on AWS)", "platform_self_delivery", "", "SAP migration waves", "MB-S03", "Waves beyond owners' capacity")
inc("I-MB-05", "Mercedes", "T4", "plm_core", "", "CONTACT Software and Siemens (PLM.AI platform owners)", "platform_self_delivery", "", "PLM.AI core platform build", "MB-S06", "If E/E data migration is left to partners")
write("incumbents.csv", INC, ["incumbent_id", "account", "theme_id", "subtheme", "unit", "holder", "lock_type", "contract_end", "scope", "evidence_signal_ids", "reopen_watch"])

# --------------------------------------------------------------------------------------
# captives.csv
# --------------------------------------------------------------------------------------
CAP = [
    dict(captive_id="C-VW-01", account="VW", captive="CARIAD", theme_id="T10", unit="", core_scope="Vehicle software integration", source_id="S18"),
    dict(captive_id="C-VW-02", account="VW", captive="VW Group Services (13,500+ staff)", theme_id="T11", unit="", core_scope="Accounting, quality, logistics and data-engineering shared services", source_id="S22"),
    dict(captive_id="C-VW-03", account="VW", captive="VW Group Digital Solutions India (3,800+)", theme_id="T5", unit="", core_scope="IT and engineering capacity", source_id="S26"),
    dict(captive_id="C-BMW-01", account="BMW", captive="Critical TechWorks, TechWorks India (Tata), TechWorks Romania (NTT DATA)", theme_id="T5", unit="", core_scope="Offshore IT and software capacity", source_id="S53"),
    dict(captive_id="C-BMW-02", account="BMW", captive="BMW TechWorks Romania (NTT DATA JV)", theme_id="T1", unit="", core_scope="Building AI agents for the business (built AIconic)", source_id="S33"),
    dict(captive_id="C-BMW-03", account="BMW", captive="BMW China IT and LingYue Digital", theme_id="", unit="China", core_scope="All China IT on local stacks", source_id="S53"),
    dict(captive_id="C-MB-01", account="Mercedes", captive="MBRDI (Mercedes-Benz Research and Development India)", theme_id="T5", unit="", core_scope="Engineering and IT delivery capacity", source_id="S78"),
    dict(captive_id="C-MB-02", account="Mercedes", captive="Mercedes-Benz China board and local IT", theme_id="", unit="China", core_scope="All China IT on local stacks", source_id="S77"),
]
write("captives.csv", CAP, ["captive_id", "account", "captive", "theme_id", "unit", "core_scope", "source_id"])

# --------------------------------------------------------------------------------------
# accounts.csv  (rules and calendar)
# --------------------------------------------------------------------------------------
ACC = [
    dict(account="VW", name="Volkswagen Group", payback_ceiling_months="", job_guarantee="Works councils; Future Plan exits by agreement", calendar="Dec 2026 engineering tenders (negotiation to Feb 2027); Global IT TOP 10 half-yearly sprints; Planning Round 75 late 2026/early 2027",
         sourcing_rule="In-house first; captives preferred; every idea must pay inside the EUR 31bn cost programme", context="Revenue about EUR 315bn; 2026 operating margin up to 1%", source_ids="S24;S02"),
    dict(account="BMW", name="BMW Group", payback_ceiling_months="12", job_guarantee="Voluntary programme only", calendar="Spring 2027 'further measures' decision; mid-2027 agency launch in first markets; Germany 1 Jul 2028",
         sourcing_rule="Agentic AI must self-finance in about 12 months (CIO); hubs keep the build", context="Margin guidance cut in 2026", source_ids="S30;S32"),
    dict(account="Mercedes", name="Mercedes-Benz Group", payback_ceiling_months="", job_guarantee="Job guarantee to end-2034; voluntary exits only", calendar="New CIO's first 100 days to early Jan 2027; Bertha mainframe exit 2027; exit window to 30 Sep 2027",
         sourcing_rule="Captive-first for capacity (MBRDI); AI-execution capability wins deals (HCLTech precedent)", context="2026 outlook cut in Oct 2026", source_ids="S76;S63"),
]
write("accounts.csv", ACC, ["account", "name", "payback_ceiling_months", "job_guarantee", "calendar", "sourcing_rule", "context", "source_ids"])

# --------------------------------------------------------------------------------------
# buyers.csv  (names only from public announcements; one place, easy to update/delete)
# --------------------------------------------------------------------------------------
BUY = [
    dict(buyer_id="VW-STARS", account="VW", name="Hauke Stars", role="Board member for IT", unit="Volkswagen AG", status="current", in_post_since="2022-02-01", confirmed_on="2026-12-05", source_id="S04", note=""),
    dict(buyer_id="VW-VASSAROTTI", account="VW", name="Sophie Vassarotti", role="Head of Group Data and AI", unit="Group IT", status="current", in_post_since="", confirmed_on="2026-10-21", source_id="S06", note=""),
    dict(buyer_id="VW-JAHN", account="VW", name="Martin Jahn", role="VW brand board, Sales, Marketing and After Sales", unit="Brand Group Core", status="current", in_post_since="2026-10-01", confirmed_on="2026-12-05", source_id="S05", note=""),
    dict(buyer_id="VW-PAETOW", account="VW", name="Stefanie Paetow", role="Business owner, ONE.CRM and Customer Care", unit="Group Sales", status="current", in_post_since="", confirmed_on="2025-07-15", source_id="S07", note="Champion candidate, not economic buyer"),
    dict(buyer_id="VW-SCHNAKE", account="VW", name="Karsten Schnake", role="Board member for Procurement, Volkswagen brand", unit="Volkswagen brand", status="current", in_post_since="2025-11-01", confirmed_on="2026-12-05", source_id="S25", note=""),
    dict(buyer_id="BMW-DECKER", account="BMW", name="Franz Decker", role="CIO and SVP Group IT", unit="Group IT", status="current", in_post_since="", confirmed_on="2026-12-05", source_id="S34", note=""),
    dict(buyer_id="BMW-MERTL", account="BMW", name="Walter Mertl", role="CFO", unit="Board of Management", status="current", in_post_since="", confirmed_on="2026-09-30", source_id="S30", note=""),
    dict(buyer_id="BMW-GOLLER", account="BMW", name="Jochen Goller", role="Board member, Customer, Brands, Sales", unit="Board of Management", status="current", in_post_since="", confirmed_on="2026-09-30", source_id="S30", note=""),
    dict(buyer_id="BMW-DURACH", account="BMW", name="Stephan Durach", role="SVP Connected Company", unit="Connected Company", status="current", in_post_since="", confirmed_on="", source_id="S45", note="Role from account research; confirm"),
    dict(buyer_id="BMW-BURESCH", account="BMW", name="Alexander Buresch", role="Head of BMW Group Financial Services (former CIO)", unit="Financial Services", status="current", in_post_since="", confirmed_on="", source_id="S31", note="Not the IT buyer any more"),
    dict(buyer_id="MB-MALOTTKI", account="Mercedes", name="Jonas von Malottki", role="CIO", unit="Group IT", status="current", in_post_since="2026-10-01", confirmed_on="2026-12-05", source_id="S60", note="Corroborated by Stuttgarter Zeitung"),
    dict(buyer_id="MB-SEEGER", account="Mercedes", name="Britta Seeger", role="Board member, People and Enterprise Tech", unit="Board of Management", status="current", in_post_since="2026-03", confirmed_on="2026-12-05", source_id="S64", note=""),
    dict(buyer_id="MB-WILHELM", account="Mercedes", name="Harald Wilhelm", role="CFO", unit="Board of Management", status="current", in_post_since="", confirmed_on="2026-10-29", source_id="S76", note=""),
    dict(buyer_id="MB-BURZER", account="Mercedes", name="Joerg Burzer", role="CTO, owner of PLM.AI", unit="Board of Management", status="current", in_post_since="", confirmed_on="2026-10-16", source_id="S67", note=""),
    dict(buyer_id="MB-LEHMANN", account="Mercedes", name="Katrin Lehmann", role="Former CIO (left 1 Sep 2026)", unit="Group IT", status="former", in_post_since="2024-04-01", confirmed_on="2026-07-13", source_id="S62", note="Still named as CIO in some vendor case studies"),
]
write("buyers.csv", BUY, ["buyer_id", "account", "name", "role", "unit", "status", "in_post_since", "confirmed_on", "source_id", "note"])

# --------------------------------------------------------------------------------------
# channels.csv  (warm channels only, step 15 section 4D)
# --------------------------------------------------------------------------------------
CH = [
    dict(channel_id="client_contact", name="Existing client contact (delivery or account team)"),
    dict(channel_id="partner_cosell", name="Partner co-sell (AWS, Microsoft, SAP or Salesforce account team)"),
    dict(channel_id="briefing", name="Executive briefing or event"),
    dict(channel_id="tender", name="Response to an open tender"),
    dict(channel_id="letter", name="Letter or proposal to a named role"),
]
write("channels.csv", CH, ["channel_id", "name"])

# --------------------------------------------------------------------------------------
# offers.csv (cross-account patterns, step 11)
# --------------------------------------------------------------------------------------
OFF = [
    dict(pattern="P1", offer="AI estate control tower", description="Eight-week AI value audit, then managed AgentOps: inventory, run-cost, realised value, AI Act class", prove_at="BMW", sequence="BMW (B2) in Q1 2027, then VW (V1) and Mercedes (M2)", insight_asset="Proving AI value inside 12 months: what your agents are actually worth"),
    dict(pattern="P2", offer="Mainframe exit factory", description="GO2Cloud method + AWS Transform + test automation + knowledge capture", prove_at="Mercedes", sequence="Mercedes (M1), then BMW (B4) and VW (V5)", insight_asset="The risks in the last 12 months of a mainframe exit"),
    dict(pattern="P3", offer="AI-ready engineering data", description="PLM migration plus data curation for industry models and agentic development", prove_at="Mercedes (EE-PDM if current), else BMW", sequence="Mercedes (M4) if EE-PDM is current, else BMW (B5)", insight_asset="Engineering data that AI can use"),
    dict(pattern="P4", offer="After-sales agent layer", description="Agents on connected-car and CRM data: workshop diagnostics, warranty triage, lead follow-up", prove_at="BMW, then VW", sequence="BMW (B1), then VW (V2) and TRATON (V6)", insight_asset="When the OEM owns the customer: after-sales revenue in the agency model"),
    dict(pattern="P5", offer="Remove work, not people", description="Process mining + agents + knowledge capture timed to voluntary-exit waves", prove_at="BMW", sequence="BMW (B3), then VW (V7)", insight_asset="Removing work, not people"),
    dict(pattern="P6", offer="(none: SDV and in-vehicle software)", description="Locked at all three accounts", prove_at="never", sequence="Do not pursue", insight_asset=""),
]
write("offers.csv", OFF, ["pattern", "offer", "description", "prove_at", "sequence", "insight_asset"])

# --------------------------------------------------------------------------------------
# open_pursuits.csv  (ILLUSTRATIVE: Capgemini CRM data is internal; these are assumed)
# --------------------------------------------------------------------------------------
PUR = [
    dict(pursuit_id="OP-VW-01", account="VW", theme_id="T7", name="ONE.CRM next wave: additional markets and service features", stage="Proposal", owner_role="Client partner VW Group", basis="ASSUMED - illustrative stand-in for CRM data", related_ideas="V2"),
    dict(pursuit_id="OP-VW-02", account="VW", theme_id="T3", name="XL2: S/4HANA production and logistics wave", stage="Negotiation", owner_role="XL2 managing director", basis="ASSUMED - illustrative stand-in for CRM data", related_ideas="V4"),
    dict(pursuit_id="OP-BMW-01", account="BMW", theme_id="T6", name="ConnectedDrive platform: Neue Klasse scale-up and run extension", stage="Qualification", owner_role="Client partner BMW Group", basis="ASSUMED - illustrative stand-in for CRM data", related_ideas="B1"),
    dict(pursuit_id="OP-MB-01", account="Mercedes", theme_id="T4", name="Automated-driving data platform renewal 2027+", stage="Proposal", owner_role="Client partner Mercedes-Benz", basis="ASSUMED - illustrative stand-in for CRM data", related_ideas="M4"),
    dict(pursuit_id="OP-MB-02", account="Mercedes", theme_id="T2", name="GO2Cloud follow-on: next ordering-adjacent applications", stage="Qualification", owner_role="Client partner Mercedes-Benz", basis="ASSUMED - illustrative stand-in for CRM data", related_ideas="M1"),
]
write("open_pursuits.csv", PUR, ["pursuit_id", "account", "theme_id", "name", "stage", "owner_role", "basis", "related_ideas"])
print("ok")

# --------------------------------------------------------------------------------------
# capabilities.csv  (Capgemini's public automotive offer catalogue, research step 2)
# evidence: Strong = named OEM proof; Medium = unnamed or partial; Weak = demo or survey only
# --------------------------------------------------------------------------------------
CAPS = [
    ("CAP-01", "SDV engineering and SDV Factory (with AWS)", "One toolchain linking requirements, ALM, MBSE and E/E architecture; virtual development and validation", "SDV Factory; Trusted Vehicle on AWS", "Leader in Everest and IDC SDV assessments; no named OEM for SDV Factory", "Head of E/E and vehicle software", "Medium", "T10", "https://www.capgemini.com/solutions/software-defined-vehicle/"),
    ("CAP-02", "ADAS/AD validation and data", "Data logging, petabyte data pipelines, xIL testing, homologation support", "DASV with Mini Logger, Ranger and Trackster", "Mercedes automated-driving big-data platform since 2019; Valeo L2+ validation (Sep 2025)", "Head of ADAS validation", "Strong", "T4;T10", "https://www.capgemini.com/ca-en/solutions/advanced-driver-assistance-autonomous-driving-systems-adas-ad/"),
    ("CAP-03", "AI-augmented software engineering", "Gen AI in the development lifecycle, with productivity measured", "SWE measurement protocol; RAISE", "GitHub Copilot roll-out measured at an unnamed German automaker", "CIO; head of software engineering", "Medium", "T5", "https://www.capgemini.com/us-en/news/client-stories/highlighting-how-ai-enhanced-coding-for-an-automotive-giant/"),
    ("CAP-04", "PLM and engineering data", "PLM, manufacturing operations management, PLM-ERP links, data migration", "Piterion accelerators; Teamcenter on AWS", "BMW powertrain effectivity control; Mercedes EE-PDM", "Head of PLM or engineering IT", "Strong", "T4", "https://www.capgemini.com/news/client-stories/implementing-optimized-effectivity-control-for-a-leading-oem/"),
    ("CAP-05", "Intelligent Manufacturing Services for Automotive", "OT/IT convergence, physical AI, robotics on the shop floor", "Edge-AI CoE; NVIDIA agentic stack", "Bentley manufacturing systems (Jun 2026)", "VP manufacturing digital; plant IT", "Medium", "T8", "https://www.capgemini.com/ca-en/solutions/intelligent-manufacturing-services-for-automotive/"),
    ("CAP-06", "Catena-X demand and capacity accelerator", "Exchanges demand and capacity data with suppliers over Catena-X", "DCP accelerator", "Pilot with an unnamed major OEM", "Head of supply-chain planning", "Weak", "T12;T13", "https://www.capgemini.com/solutions/demand-capacity-planning-accelerator-by-capgemini"),
    ("CAP-07", "Order Simulation for Automotive on SAP", "Predicts future vehicle configurations for parts planning", "SaaS on SAP", "No client found", "Head of order management", "Weak", "T3", "https://www.capgemini.com/us-en/industries/automotive/enterprise-management-for-automotive"),
    ("CAP-08", "Sustainable value chain", "Supplier decarbonisation, emissions transparency, sustainable sourcing", "Sustainability services", "Highest-placed Leader, Everest Sustainable Value Chain 2026", "CPO; head of sustainability", "Medium", "T13", "https://www.capgemini.com/us-en/news/analyst-recognition/capgemini-recognized-as-the-highest-designated-leader-in-everest-groups-sustainable-value-chain-services-peak-matrix-assessment-2026/"),
    ("CAP-09", "CRM and omnichannel (Salesforce, MuleSoft)", "Global CRM template, then market roll-outs", "ONE.CRM template", "VW Group and CARIAD ONE.CRM", "Head of sales and marketing IT", "Strong", "T7", "https://www.capgemini.com/news/client-stories/volkswagen-group-and-capgemini-drive-large-scale-crm-transformation-with-an-omnichannel-salesforce-platform/"),
    ("CAP-10", "Connected-vehicle backend", "Vehicle connectivity platform, messaging, remote wake-up, OTA support", "Trusted Vehicle", "BMW ConnectedDrive platform, built and run on AWS", "Head of connected-vehicle backend", "Strong", "T6", "https://www.capgemini.com/news/client-stories/premium-oem-provides-global-vehicle-backend-connectivity-via-cloud-based-platform/"),
    ("CAP-11", "Vehicle distribution data", "IoT tracking of vehicles from plant to dealer handover", "None named", "BMW vehicle-distribution tracking on AWS", "Head of vehicle logistics", "Strong", "T6;T8", "https://www.capgemini.com/be-en/news/client-stories/premium-oem-leverages-iot-based-data-in-the-cloud-to-track-vehicles-in-distribution/"),
    ("CAP-12", "Digital Core for Automotive (SAP S/4HANA, RISE)", "ERP transformation and run", "AutoPath; CIA4AUTO", "VW XL2 programme (Audi joint venture)", "CIO; CFO; head of SAP", "Strong", "T3", "https://www.capgemini.com/solutions/digital-core-for-automotive/"),
    ("CAP-13", "Mainframe and legacy modernisation", "COBOL to Java on AWS, with gen AI agents", "CAP360; AWS Transform; 16,000 mainframe specialists", "Mercedes GO2Cloud (Global Ordering)", "CIO; head of IT platforms", "Strong", "T2", "https://www.capgemini.com/us-en/wp-json/wp/v2/posts/765819"),
    ("CAP-14", "Application portfolio and cloud assessment (eAPM)", "Scores each application for cloud move and rationalisation", "eAPM / Clear Sight IT Decision Maker", "BMW: about 5,200 applications assessed", "CIO office; enterprise architecture", "Strong", "T1;T2;T3", "https://www.capgemini.com/gb-en/news/client-stories/in-depth-application-assessment-facilitates-cloud-transformation-for-leading-oem/"),
    ("CAP-15", "ADMnext (application development and maintenance)", "Runs and modernises applications under SLAs", "ADMnext", "MBRDI application development and maintenance award (2020)", "Head of application management", "Strong", "T9;T5", "https://www.capgemini.com/news/press-releases/capgemini-selected-as-a-leading-partner-for-delivery-transformation-and-operational-excellence-by-leading-german-auto-manufacturer/"),
    ("CAP-16", "Intelligent Business Operations (Capgemini + WNS)", "Runs finance, procurement and customer operations as AI-enabled services", "Agentic gallery; RAISE", "Daimler Truck procurement process mining", "CFO; head of global business services", "Medium", "T11", "https://alternate.ucwe.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Success-Story_Daimler_Truck.pdf"),
    ("CAP-17", "Carve-outs and programme steering (Invent)", "Separates IT estates; runs a programme office", "Invent PMO method", "Daimler Truck IT separation across 500 locations", "CIO; M&A lead", "Strong", "T9;T11", "https://www.capgemini.com/gb-en/wp-content/uploads/sites/5/2026/05/Daimler-Truck-IT-Carve-Out-Case-study.pdf"),
    ("CAP-18", "Data and AI / agentic AI (RAISE)", "Builds, governs, monitors and orchestrates AI agents", "RAISE; agentic gallery with NVIDIA NIM", "Bentley data and AI foundation", "CDO; CIO", "Medium", "T1;T12;T6;T7", "https://www.capgemini.com/gb-en/solutions/agentic-ai-for-enterprise-by-capgemini/"),
    ("CAP-19", "Physical and edge AI", "AI in robots, cameras and edge devices", "AI Robotics & Experiences Lab", "Gartner Market Shaper; no named OEM", "Head of manufacturing innovation", "Weak", "T8", "https://www.capgemini.com/us-en/news/press-releases/ambarella-engages-capgemini-to-help-accelerate-enterprise-adoption-of-edge-and-physical-ai/"),
]
write("capabilities.csv", [dict(capability_id=c[0], offer=c[1], what_it_does=c[2], assets=c[3], best_proof=c[4],
                                typical_buyer=c[5], evidence=c[6], themes=c[7], source_url=c[8]) for c in CAPS],
      ["capability_id", "offer", "what_it_does", "assets", "best_proof", "typical_buyer", "evidence", "themes", "source_url"])
