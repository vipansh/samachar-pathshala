# Template that built the first three topic notes (20 Dec 2026). Copy the page() pattern for a new note; output goes to docs/notes/.
import subprocess, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'docs' / 'notes'; OUT.mkdir(exist_ok=True)

CSS = """
@page{size:A4;margin:13mm 13mm 14mm}
*{box-sizing:border-box}
body{font-family:'Inter',Arial,sans-serif;font-size:9.6pt;line-height:1.42;color:#1b1b1b;margin:0}
h1{font-family:Georgia,serif;font-size:19pt;margin:0 0 2px;color:#0f2742}
.sub{color:#555;font-size:9pt;margin-bottom:8px}
h2{font-family:Georgia,serif;font-size:12pt;color:#0f2742;border-bottom:1.5px solid #c9a227;padding-bottom:2px;margin:12px 0 5px;break-after:avoid}
h3{font-size:10pt;margin:8px 0 3px;color:#7a2e0e;break-after:avoid}
ul{margin:3px 0 4px 16px;padding:0} li{margin:1.5px 0}
.cols{column-count:2;column-gap:16px}
.box{border:1px solid #d8d2c0;background:#fbf8ef;border-radius:5px;padding:6px 9px;margin:6px 0;break-inside:avoid}
.kw span{display:inline-block;background:#0f2742;color:#fff;border-radius:3px;padding:1px 6px;margin:2px 3px 2px 0;font-size:8.6pt}
table{border-collapse:collapse;width:100%;font-size:9pt;margin:4px 0;break-inside:avoid}
th,td{border:1px solid #cfc8b4;padding:3px 6px;text-align:left;vertical-align:top}
th{background:#efe8d3}
.q{font-style:italic}
.tag{font-size:8pt;color:#7a2e0e;font-weight:700;text-transform:uppercase;letter-spacing:.04em}
.src{font-size:7.8pt;color:#555;word-break:break-all}
.ans{color:#1d5b2e}
"""

def page(title, sub, body):
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body><h1>{title}</h1><div class='sub'>{sub}</div>{body}</body></html>"

def kw(words):
    return "<div class='box kw'><b>Keywords to use in answers:</b><br>" + ''.join(f'<span>{w}</span>' for w in words) + "</div>"

def quotes(rows):
    return "<table><tr><th style='width:28%'>Who</th><th>Line you can quote</th></tr>" + ''.join(f"<tr><td>{a}</td><td class='q'>“{b}”</td></tr>" for a,b in rows) + "</table>"

def mcq(items):
    return "<ol>" + ''.join(f"<li>{q}<br><span class='ans'><b>Answer:</b> {a}</span></li>" for q,a in items) + "</ol>"

def sources(urls):
    return "<h2>Sources</h2><div class='src'>" + '<br>'.join(urls) + "</div>"

# ---------------- 1. G20 Doral ----------------
g20 = page("G20 Miami Summit 2026: the Doral Declaration",
"21st G20 Leaders' Summit, Trump National Doral, Miami (USA), 14–15 December 2026 · UPSC notes for Prelims and Mains (GS-II: International Relations, groupings)",
"""
<div class='box'><b>In one line:</b> The G20 under the US presidency produced a 'back-to-basics' declaration on growth, deregulation, energy and 'Super Intelligence'. It left out climate change and named no war. Brazil refused to endorse it and South Africa was kept out, so it is <b>not a consensus document</b>.</div>

<h2>1. Basic facts (Prelims)</h2>
<table>
<tr><th>Item</th><th>Fact</th></tr>
<tr><td>Summit</td><td>21st G20 Leaders' Summit, US presidency, held at Trump National Doral, Miami (Dec 14–15, 2026)</td></tr>
<tr><td>Theme</td><td>'Unleashing Prosperity, Delivering Real Results'. Three sessions: Growth and Deregulation, Energy Abundance, Innovation</td></tr>
<tr><td>Outcome</td><td>Doral Declaration, endorsed by 19 of 21 members and 17 guest countries. <b>Brazil</b> did not endorse; <b>South Africa</b> was not invited</td></tr>
<tr><td>Firsts</td><td>First G20 leaders' text since 2008 without climate change. The summit nearly ended with no declaration for the first time since 2008</td></tr>
<tr><td>AI wording</td><td>Uses 'Super Intelligence (SI)'; a footnote notes that some countries say 'AI'</td></tr>
<tr><td>Next hosts</td><td>UK 2027 (innovation focus), Republic of Korea 2028, Mexico 2029, Saudi Arabia 2030. Poland is to be a guest country</td></tr>
<tr><td>Sideline</td><td>First leaders' summit of <b>ACITI</b> (Australia–Canada–India Technology and Innovation Partnership)</td></tr>
</table>

<h2>2. What the declaration says, section by section</h2>
<div class='cols'>
<h3>Growth and regulation</h3>
<ul><li>Regulation should be <i>well-calibrated and fit-for-purpose</i>. Standard-setters should work with the private sector to remove 'unnecessary impediments'.</li>
<li>Covers supply chains, MSMEs, labour, financial literacy and global imbalances.</li>
<li><b>Debt:</b> welcomes more predictable, timely and orderly debt treatments under the <b>G20 Common Framework</b> (set up in 2020). Backs IMF and World Bank help for countries with heavy debt service.</li></ul>
<h3>Energy (39 mentions)</h3>
<ul><li>Each country has a <b>sovereign right to choose its energy mix</b>. The approach is technology-neutral, with no fossil-fuel phase-out.</li>
<li>Calls for a diversified energy mix, robust grids and storage, cross-border interconnections, nuclear power, faster permitting, and water reuse alongside desalination.</li>
<li><b>Clean cooking</b> through LPG, electric cooking, natural gas, biofuels and advanced biomass; 'energy access for all'.</li>
<li><b>Critical minerals:</b> resilient, affordable, secure and diversified value chains, with recycling, stockpiling and local value addition.</li></ul>
<h3>Innovation</h3>
<ul><li>Secure and trustworthy use of SI in the public sector; workforce upskilling; intellectual property.</li>
<li>Each country regulates technology itself, through voluntary cooperation.</li>
<li><b>Carolina Principles</b> (G20 ministerial, North Carolina, Sept 2026): a non-binding framework on emerging technology that limits new regulation to genuinely new risks.</li></ul>
<h3>Trade</h3>
<ul><li>Condemns <b>'food weaponisation'</b>, meaning blocking food or farm inputs to extract unrelated geopolitical concessions. Transparent public-policy measures are not covered.</li>
<li>Commits to banning goods made wholly or partly with <b>forced labour</b>; also addresses excess capacity and the <b>Most Favoured Nation</b> principle.</li></ul>
<h3>Security-linked items</h3>
<ul><li>Condemns terrorism 'in all its forms and manifestations' and commits to <b>FATF</b> standards against illicit finance.</li>
<li>Calls for 'free, safe and predictable navigation' through the <b>Strait of Hormuz, Bab-el-Mandeb and the Black Sea</b>, and for seafarer safety. The South China Sea is only hinted at.</li>
<li>Pledges to tackle irregular migration through cooperation.</li>
<li>Acknowledges 'ongoing wars and conflicts' without naming Ukraine or Gaza.</li></ul>
<h3>Health</h3>
<ul><li>Welcomes over <b>$2.5 bn</b> pledged for the <b>Ebola</b> outbreak in the Democratic Republic of Congo and asks for timely disbursement.</li></ul>
</div>

<h2>3. India at Doral</h2>
<ul><li>India <b>endorsed</b> the declaration. The government says it reflects Indian priorities: energy and food security, the sovereign right to an energy mix, seafarer safety, condemnation of terrorism and clean cooking.</li>
<li>PM Modi spoke in all 3 sessions and made <b>10 proposals</b>:
<table><tr><th>Proposal</th><th>Aim</th></tr>
<tr><td>G20 DEEP (Deregulation Exchange for Enterprise and Prosperity)</td><td>A voluntary platform for sharing reform and deregulation practices</td></tr>
<tr><td>G20 FAIR (Fair and Accountable International Ratings)</td><td>More transparent sovereign credit ratings, so developing countries are not overcharged</td></tr>
<tr><td>G20 FAST (Fast, Affordable and Secure Transfers)</td><td>Cheaper, faster cross-border remittances with interoperable payments</td></tr>
<tr><td>G20 Clean Cooking Partnership</td><td>Technology-neutral clean cooking (LPG, electric)</td></tr>
<tr><td>Grid Equipment Supply Chain Initiative</td><td>Secure supply of transformers and other grid equipment</td></tr>
<tr><td>Joint recycling centres</td><td>Battery-scrap and urban-mining recycling in the Global South (builds on India's 2025 Critical Minerals Circularity idea)</td></tr>
<tr><td>Seafarer welfare and maritime security</td><td>Safety of crews in conflict-hit sea lanes</td></tr>
<tr><td>AI Compute Access Partnership</td><td>Computing power for researchers and start-ups in the Global South</td></tr>
<tr><td>G20 Start-up Innovation Fund</td><td>Pools public, development and private capital</td></tr>
<tr><td>AI skilling and child-safe AI</td><td>Youth skills and safeguards for children online</td></tr></table></li></ul>

<h2>4. Words and lines to quote</h2>
""" + quotes([
("PM Modi, growth session","For us, reform has not been a compulsion. It has been our conviction."),
("Doral Declaration, on energy","Energy security is fundamental to economic growth, national security, and human flourishing."),
("Doral Declaration, on sea lanes","free, safe, and predictable navigation"),
("Doral Declaration, on terrorism","terrorism in all its forms and manifestations"),
("Doral Declaration, on the host year","back-to-basics approach … making the G20 great again"),
("President Lula (Brazil)","Climate issue is not a fantasy of NGOs (he also called the text a 'useless document')"),
]) + kw(["energy abundance","sovereign energy choice","technology-neutral","Super Intelligence","deregulation","food weaponisation","Common Framework","chokepoints","consensus deficit","G20 legitimacy","Global South voice","minilateralism","Troika","New Delhi Declaration 2023 (contrast)","Vasudhaiva Kutumbakam"]) + """

<h2>5. Mains analysis</h2>
<div class='cols'>
<h3>Why it matters / positives</h3>
<ul><li><b>Pragmatic agenda:</b> energy security, grids, critical minerals and clean cooking match the needs of developing countries. Clean cooking with LPG echoes India's Ujjwala scheme.</li>
<li>Recognising the right to choose one's energy mix protects developing countries from one-size-fits-all transition demands (common but differentiated responsibilities in practice).</li>
<li>The strong language on terrorism, FATF and food weaponisation fits India's long-held positions.</li>
<li>Maritime chokepoints and seafarer safety matter directly to India's energy imports and its seafarers.</li>
<li>The Common Framework and credit-rating reform (FAIR) address the Global South's debt problems.</li></ul>
<h3>Concerns / criticism</h3>
<ul><li><b>Climate silence:</b> a step back from every declaration since 2008, including the 2023 New Delhi text, just after COP31 failed to agree a final pact.</li>
<li><b>Legitimacy:</b> excluding South Africa, a founding member and the first African host (2025), and Brazil's refusal break the G20's consensus tradition.</li>
<li>It is non-binding, with no timelines or finance, so implementation is doubtful.</li>
<li>Agenda swings with each host (no permanent secretariat), and US–China bilateral deals overshadow the multilateral process.</li>
<li>Not naming Ukraine or Gaza weakens its value as a crisis-management forum.</li>
<li>'Super Intelligence' framing plus purely national AI rules mean fragmented governance; there is no shared safety baseline.</li></ul>
</div>
<div class='box'><b>Way forward:</b> binding host rules against excluding members; a lean permanent secretariat working with the Troika; annual implementation scorecards; MDB blended finance for grids and clean cooking; pilot AI and semiconductor standards in smaller groups (such as ACITI) and scale them up to the G20; restore climate under the UK presidency.</div>

<h2>6. Static background</h2>
<ul><li><b>G20:</b> began in 1999 (after the Asian financial crisis) as a finance ministers' forum, and became a leaders' summit in 2008 (Washington, during the global financial crisis). Members are 19 countries plus the EU and the <b>African Union</b> (added at New Delhi, 2023). It has no charter or secretariat; the presidency rotates and is supported by the <b>Troika</b> (past, current and next hosts). It accounts for about 85% of world GDP, 75% of trade and two-thirds of the population.</li>
<li>Recent hosts: India 2023 (theme 'One Earth, One Family, One Future'), Brazil 2024, South Africa 2025 (first in Africa), USA 2026.</li>
<li><b>Strait of Hormuz:</b> between Iran and Oman; links the Persian Gulf and the Gulf of Oman. <b>Bab-el-Mandeb:</b> between Yemen and Djibouti/Eritrea; links the Red Sea and the Gulf of Aden. <b>Black Sea:</b> reached through the Turkish Straits (Bosporus–Dardanelles), governed by the Montreux Convention, 1936.</li>
<li><b>FATF:</b> set up in 1989 by the G7, Paris secretariat; India has been a member since 2010.</li>
<li><b>G20 Common Framework:</b> agreed in 2020 with the Paris Club to handle debt treatments beyond the pandemic-era DSSI.</li></ul>

<h2>7. Practice</h2>
<h3>Prelims-type</h3>
""" + mcq([
("Which G20 member did not endorse the 2026 Doral Declaration, though it attended?","Brazil. South Africa was not invited at all."),
("The Bab-el-Mandeb strait connects which two water bodies?","The Red Sea and the Gulf of Aden."),
("Which country will hold the G20 presidency in 2027?","The United Kingdom (then Korea 2028, Mexico 2029, Saudi Arabia 2030)."),
("G20 FAIR, proposed by India, relates to what?","Transparent and fair sovereign credit ratings."),
("When did the African Union become a permanent G20 member?","2023, at the New Delhi summit under India's presidency."),
]) + """
<h3>Mains question (250 words)</h3>
<p class='q'>"The 2026 Doral Declaration signals a shift in the G20 from consensus-driven global governance to a host-driven, growth-first agenda." Critically examine its implications for the Global South and for India.</p>
<div class='box'><b>Answer outline:</b> <b>Intro:</b> the Miami summit; 19 of 21 endorsed; first text since 2008 without climate. <b>Body 1 (shift):</b> energy abundance, deregulation, Super Intelligence; Brazil's refusal and South Africa's exclusion. <b>Body 2 (gains for the Global South and India):</b> sovereign energy choice, clean cooking, critical minerals, debt Common Framework, food weaponisation, India's DEEP, FAIR and FAST. <b>Body 3 (concerns):</b> climate silence, legitimacy and consensus deficit, non-binding text, unnamed conflicts, fragmented AI governance. <b>Way forward:</b> a secretariat with the Troika, scorecards, climate back under the UK presidency, India as a bridge using its 2023 legacy (AU inclusion). <b>Conclusion:</b> the G20 stays relevant only if it remains inclusive; India's role is to keep the Global South's voice inside it.</div>
""" + sources([
"The Hindu, Delhi, 20 Dec 2026, p.17 (Profiles: 'No consensus: Doral Declaration')",
"https://whitehouse.gov/presidential-actions/2026/12/doral-declaration",
"https://www.drishtiias.com/daily-updates/daily-news-analysis/2026-g20-miami-summit",
"https://aa.com.tr/en/economy/g20-declaration-backs-national-energy-choices-sovereignty-over-emerging-technologies/4160462",
"https://www.latintimes.com/g20-declaration-super-intelligence-omits-climate-ukraine-602832",
"https://www.pmindia.gov.in/en/news_updates/pm-participates-in-plenary-sessions-on-day-2-of-the-g20-leaders-summit-in-miami/",
"https://www.siasat.com/pm-modi-proposes-three-g20-initiatives-for-global-south-3601566/",
"https://newsonair.gov.in/g20-leaders-call-for-affordable-and-reliable-energy-supplies-and-enhanced-global-cooperation/"]))

# ---------------- 2. India–Canada CEPA ----------------
can = page("India–Canada CEPA (2026)",
"Comprehensive Economic Partnership Agreement · negotiations concluded 12 Dec 2026, Ottawa · UPSC notes for Prelims and Mains (GS-II bilateral relations; GS-III trade)",
"""
<div class='box'><b>In one line:</b> Just three years after the Nijjar row froze ties, India and Canada closed a comprehensive trade deal in under 10 months of formal talks. Canada removes duties on almost all Indian goods and pledges <b>$250 bn of investment over 15 years</b>, the largest such pledge in any Indian trade deal.</div>

<h2>1. Timeline</h2>
<table><tr><th>Year</th><th>Event</th></tr>
<tr><td>2010</td><td>CEPA talks first launched; later abandoned without a deal</td></tr>
<tr><td>2022</td><td>Relaunched around an 'Early Progress Trade Agreement' (EPTA); stalled</td></tr>
<tr><td>June 2023</td><td>Hardeep Singh Nijjar shot in Canada. Ottawa alleged links to Indian agents; India called this 'absurd'. Diplomats expelled, talks frozen</td></tr>
<tr><td>June 2025 onward</td><td>Thaw under PM Mark Carney (G7 at Kananaskis); High Commissioners restored</td></tr>
<tr><td>Nov 2025</td><td>CEPA talks announced again</td></tr>
<tr><td>2 Mar 2026</td><td>Terms of Reference signed during Carney's India visit. A CAD 2.6 bn uranium deal (Cameco with India's Department of Atomic Energy) was also signed</td></tr>
<tr><td>12 Dec 2026</td><td>Negotiations concluded after 7 rounds, during PM Modi's visit to Ottawa. Signing and ratification expected in 2027 after legal vetting</td></tr></table>

<h2>2. Key numbers (Prelims)</h2>
<div class='cols'>
<h3>India gets</h3>
<ul><li>Canada removes tariffs on <b>97.77% of tariff lines</b>, covering <b>99.64% of trade value</b>.</li>
<li>All <b>labour-intensive</b> goods become duty-free on day one: textiles and apparel (duties up to 18% removed), leather and footwear (up to 20%), gems and jewellery (up to 9%), plus furniture, toys, handicrafts, auto parts, pharmaceuticals, chemicals and machinery.</li>
<li>Zero duty on more than 90% of agricultural and processed food lines: fruit, vegetables, pickles, spice mixes, ready-to-eat meals.</li>
<li><b>Services:</b> 111 sectors and sub-sectors, including IT/ITeS, professional and business services, accounting, engineering and consultancy. There is a dedicated <b>professional mobility</b> section, plus education and <b>AYUSH</b> cooperation.</li>
<li><b>Investment:</b> <b>$250 bn over 15 years</b>, expected in infrastructure, critical minerals, nuclear and clean energy, and manufacturing.</li></ul>
<h3>Canada gets</h3>
<ul><li>Preferential access on <b>84% of India's tariff lines</b> (96.6% of trade value).</li>
<li>Expected gains: agriculture (pulses), forestry, plastics, chemicals, mineral products, industrial machinery; provisions on India's non-tariff barriers.</li>
<li>India's <b>1.5 billion people</b> join Canada's free-trade network, roughly doubling its preferential access to consumers.</li>
<li><b>Protected by India:</b> dairy and sensitive agricultural products.</li></ul>
</div>
<table><tr><th>Trade figure</th><th>Value</th></tr>
<tr><td>Bilateral trade in goods and services (2025)</td><td>About $21.3 bn (over $23 bn by some counts)</td></tr>
<tr><td>Merchandise trade</td><td>About $9.7 bn: India exports about $6.9 bn, imports about $2.8 bn (India has a surplus)</td></tr>
<tr><td>Target</td><td><b>$50 bn by 2030</b> (CAD 70 bn)</td></tr></table>

<h2>3. Compare: investment pledges in India's trade deals</h2>
<table><tr><th>Deal</th><th>Investment commitment</th><th>Note</th></tr>
<tr><td>India–EFTA TEPA (signed Mar 2024)</td><td>$100 bn over 15 years, plus 1 million jobs</td><td>First time India put an investment pledge into a trade deal. EFTA = Switzerland, Norway, Iceland, Liechtenstein</td></tr>
<tr><td>India–New Zealand FTA</td><td>$20 bn over 15 years</td><td></td></tr>
<tr><td><b>India–Canada CEPA</b></td><td><b>$250 bn over 15 years</b></td><td>The largest so far</td></tr>
<tr><td>India–EU FTA</td><td>None in the FTA</td><td>A separate investment protection agreement is being negotiated</td></tr></table>

<h2>4. Words and lines to quote</h2>
""" + quotes([
("Piyush Goyal","India–Canada CEPA is a DONE DEAL!"),
("Piyush Goyal","a win-win deal (on the conclusion of talks)"),
("Piyush Goyal, on the 17% US tariff","it can be downward, but not upward"),
("PM Carney","I'm the guy you hire in a crisis"),
("PM Carney, on trade policy","lessen our exposure to economic coercion"),
("Carney doctrine (Davos)","value-based realism, a 'Third Way'"),
]) + kw(["economic diplomacy","reset/thaw","trust deficit","diaspora as a bridge","trade diversification","China+1","de-risking","middle powers","strategic autonomy","critical minerals","energy security (uranium, LNG)","services and mobility","non-tariff barriers","investment-linked FTA","labour-intensive exports","Viksit Bharat 2047"]) + """

<h2>5. Mains analysis</h2>
<div class='cols'>
<h3>Significance</h3>
<ul><li><b>Diplomatic reset:</b> economics used to rebuild a political relationship, separating trade from the security dispute while dialogue continues.</li>
<li><b>Export jobs:</b> duty-free access for textiles, leather, gems and jewellery creates jobs in MSME clusters; Indian exporters also face a 17% US tariff, which makes alternative markets important.</li>
<li><b>Resources:</b> Canada has critical minerals (potash, uranium, nickel, lithium), LNG, pulses and fertilisers, and is a civil nuclear partner (uranium supply since 2015).</li>
<li><b>Capital:</b> Canadian pension funds are among the largest long-term investors in Indian infrastructure; the $250 bn pledge builds on this.</li>
<li><b>People:</b> a large Indian diaspora and the biggest group of international students in Canada; the mobility chapter helps professionals.</li>
<li><b>Geopolitics:</b> both are middle powers hedging against US tariffs and dependence on China; they also work together in ACITI and the G20.</li></ul>
<h3>Concerns / challenges</h3>
<ul><li>The <b>Khalistani extremism</b> issue and the Nijjar case can still flare up; ties depend on politics.</li>
<li>Investment pledges are 'facilitation' commitments, not enforceable obligations, as with EFTA.</li>
<li>Indian farmers may object to pulses and agricultural imports; Canadian farmers may push on dairy.</li>
<li>The text is not yet public; legal vetting and ratification (2027) could stall.</li>
<li>Utilisation of FTAs by Indian MSMEs is historically low (rules of origin, standards).</li>
<li>Strict Canadian standards (labelling, sustainability) can act as non-tariff barriers.</li></ul>
</div>
<div class='box'><b>Way forward:</b> publish the text and FTA-use guidance for MSMEs; a joint mechanism to track investment; keep security dialogue (extremism, organised crime) on a separate track; use the CEPA for critical-mineral and nuclear supply chains; expand education and mobility pathways.</div>

<h2>6. Practice</h2>
<h3>Prelims-type</h3>
""" + mcq([
("Under the India–Canada CEPA, what investment has Canada committed, and over how long?","$250 bn over 15 years."),
("Which was the first Indian trade deal to include a binding investment-facilitation pledge?","The India–EFTA TEPA (2024): $100 bn over 15 years."),
("India and Canada aim for what bilateral trade by 2030?","$50 bn (about CAD 70 bn)."),
("Which Canadian company signed a long-term uranium supply deal with India in March 2026?","Cameco (CAD 2.6 bn, with the Department of Atomic Energy)."),
("CEPA vs FTA: what is the difference?","A CEPA usually goes beyond goods to cover services, investment, mobility and economic cooperation."),
]) + """
<h3>Mains question (150 words)</h3>
<p class='q'>"Trade agreements can be instruments of diplomatic repair." Discuss with reference to the India–Canada CEPA.</p>
<div class='box'><b>Answer outline:</b> <b>Intro:</b> 2023 Nijjar row, then concluded in under 10 months (Dec 2026). <b>Body:</b> (a) mutual economic interests: 99.64% of trade value duty-free, $250 bn investment, 111 services sectors; (b) strategic interests: critical minerals, uranium, diaspora and students, both hedging against US tariffs and China; (c) separating economics from the security dispute builds trust step by step. <b>Limits:</b> extremism, politics, enforceability of the pledge, farm sensitivities. <b>Conclusion:</b> commerce can rebuild a relationship, but it needs a parallel security dialogue to last.</div>
""" + sources([
"The Hindu, Delhi, 20 Dec 2026, p.16 (FAQ: 'How significant is India–Canada CEPA?') and p.17 (Profile: Mark Carney); The Hindu, 19 Dec 2026, p.1",
"https://www.businesstoday.in/jobs/story/india-canada-trade-deal-250-billion-investment-commitment-to-create-millions-of-jobs-says-piyush-goyal-574430-2026-12-18",
"https://newsonair.gov.in/goverment-says-agreement-safeguards-indias-sensitive-sectors-including-dairy-and-agriculture/",
"https://aljazeera.com/news/2026/12/13/india-canada-announce-trade-deal-how-do-they-each-gain",
"https://swarajyamag.com/politics/india-canada-conclude-cepa-negotiations-aim-to-double-bilateral-trade-by-2030",
"https://www.mea.gov.in/Portal/ForeignRelation/India-Canada.pdf",
"https://gulfnews.com/business/india-and-canada-finalize-cepa-to-double-trade-by-2030-1.500783002"]))

# ---------------- 3. India–EU FTA ----------------
eu = page("India–EU Free Trade Agreement: the 'Mother of All Deals'",
"Signed 16 Dec 2026, Brussels (political conclusion 27 Jan 2026, 16th India–EU Summit, New Delhi) · UPSC notes for Prelims and Mains (GS-II groupings; GS-III trade and environment)",
"""
<div class='box'><b>In one line:</b> India's broadest and deepest trade deal ever. It joins the EU's $22.8 trillion economy with India's roughly $4 trillion economy, a market of about <b>2 billion people</b> and about 25% of world GDP. It has 20 chapters, from goods to IPR, but <b>no investment chapter</b>.</div>

<h2>1. Timeline</h2>
<table><tr><th>Year</th><th>Event</th></tr>
<tr><td>2004</td><td>India–EU Strategic Partnership</td></tr>
<tr><td>2007</td><td>Talks begin on the BTIA (Broad-based Trade and Investment Agreement)</td></tr>
<tr><td>2013</td><td>Talks suspended (autos, wine and spirits, data security, mobility, IPR)</td></tr>
<tr><td>17 Jun 2022</td><td>Relaunched as three tracks: FTA, Investment Protection Agreement, Geographical Indications Agreement. Trade and Technology Council set up the same year</td></tr>
<tr><td>27 Jan 2026</td><td>Talks concluded at the 16th India–EU Summit, New Delhi. A Security and Defence Partnership was also agreed</td></tr>
<tr><td>16 Dec 2026</td><td>Signed in Brussels (Modi, von der Leyen, Costa; signatories Goyal and Šefčovič)</td></tr>
<tr><td>Next</td><td>Ratification by the European Parliament and the Union Cabinet, about 3 to 4 months</td></tr></table>

<h2>2. Market access in numbers (Prelims)</h2>
<table><tr><th></th><th>EU opens to India</th><th>India opens to the EU</th></tr>
<tr><td>Tariffs removed on day one</td><td><b>90.7%</b> of trade value</td><td><b>30%</b> of trade value</td></tr>
<tr><td>Phased removal</td><td>+2.9%, for <b>93.6%</b> in total</td><td>+63.1%, for <b>93.1%</b> in total</td></tr>
<tr><td>Reduced duty or tariff-rate quota</td><td>About 6% more (over 99% of Indian exports get some preference)</td><td>3.7% more</td></tr>
<tr><td>Excluded</td><td>Meat, dairy, honey, rice, sugar, tobacco (8.2% of India's farm exports)</td><td>Beef, poultry, dairy, fish, rice, wheat, fruit and vegetables, nuts, edible oils, tea, coffee, spices, tobacco</td></tr>
<tr><td>Services</td><td>Commitments in <b>144</b> sub-sectors</td><td>Commitments in <b>102</b> sub-sectors</td></tr></table>
<div class='cols'>
<h3>India's winners</h3>
<ul><li>Labour-intensive sectors go duty-free on day one: textiles, apparel, leather and footwear, toys, sports goods (current duties 4.7–17%). This puts India level with Bangladesh, Vietnam and Turkey.</li>
<li><b>Marine:</b> about 96% of lines duty-free, ending the disadvantage against Vietnam, Ecuador and Morocco; coastal clusters benefit.</li>
<li><b>Agriculture:</b> 63.2% of export value duty-free immediately, plus 9.5% phased.</li>
<li><b>Mobility:</b> an assured regime for Business Visitors, Intra-Corporate Transferees (and their spouses and dependents), Contractual Service Suppliers and Independent Professionals. A five-year framework to work on <b>social security agreements</b>; student mobility and post-study work.</li></ul>
<h3>EU's winners</h3>
<ul><li>Chemicals, cosmetics, plastics, machinery, car parts, ceramics, boats.</li>
<li><b>Cars:</b> a quota of <b>1 lakh petrol or diesel cars a year, rising to 1.6 lakh over 10 years</b>, for large-engine and high-priced cars. EV concessions begin only in year 5.</li>
<li><b>Wine:</b> duty cut over 7 years to 30% (€2.5–10 bottles) and 20% (above €10).</li>
<li>EU exporters are estimated to save up to €4 bn a year in duties.</li></ul>
</div>

<h2>3. Rules beyond tariffs</h2>
<ul><li><b>CBAM annex:</b> India gets <b>most-favoured-nation treatment</b> on CBAM, so any flexibility the EU gives another country automatically extends to India. India's <b>Carbon Credit Trading Scheme (CCTS)</b> is recognised in the EU's draft CBAM framework, so carbon prices paid in India can be offset. There is also technical cooperation on carbon pricing.</li>
<li><b>Rapid Reaction Mechanism</b> to deal with problems from current and future EU regulations.</li>
<li><b>IPR chapter:</b> reaffirms WTO TRIPS and keeps India's right to <b>compulsory licensing</b> for public health (generic medicines).</li>
<li>Chapters on digital trade, sanitary and phytosanitary rules, technical barriers to trade, competition, dispute settlement, SMEs and sustainable development.</li>
<li><b>Left out:</b> investment protection (a separate bilateral investment agreement is being negotiated; India ended most old BITs around 2017) and <b>Geographical Indications</b> (a separate agreement).</li></ul>

<h2>4. Words and lines to quote</h2>
""" + quotes([
("Ursula von der Leyen, Commission President","This is the mother of all deals."),
("von der Leyen (on conclusion)","a tale of two giants"),
("von der Leyen","rules-based cooperation still delivers"),
("Maroš Šefčovič, EU Trade Commissioner","Now let's make it the mother of all dividends."),
("PM Modi","a new blueprint for our shared prosperity"),
("Commerce Secretary Rajesh Agrawal","the broadest and deepest trade agreement India has entered into"),
]) + kw(["mother of all deals","strategic autonomy","de-risking","China+1","trade diversification","rules-based order","Brussels effect","green protectionism (CBAM)","carbon pricing","CCTS","non-tariff barriers","tariff-rate quota","compulsory licensing","mobility of professionals","labour-intensive exports","GSP graduation","Viksit Bharat 2047","IMEC corridor"]) + """

<h2>5. Mains analysis</h2>
<div class='cols'>
<h3>Significance for India</h3>
<ul><li><b>Diversification:</b> together with Canada and the interim US deal (Dec 2026), a 'hat-trick' that reduces dependence on any one market in a time of tariff wars.</li>
<li><b>Jobs:</b> labour-intensive and marine sectors, important for MSMEs and coastal states; India's exports to the EU in such sectors are about $33 bn of an estimated $75 bn at stake.</li>
<li><b>Climate trade:</b> the CBAM safeguards and CCTS link reduce the risk of 'green protectionism' hurting Indian steel and aluminium.</li>
<li><b>Services and talent:</b> 144 sub-sectors, Global Capability Centres, mobility for skilled workers.</li>
<li><b>Technology and investment:</b> chips, clean tech, defence industry (with the new Security and Defence Partnership); IMEC connectivity.</li>
<li><b>Geopolitics:</b> two large democracies seeking strategic autonomy from the US–China rivalry.</li></ul>
<h3>Concerns / challenges</h3>
<ul><li><b>Asymmetry:</b> India removes duties mostly over time (30% on day one), while the EU's regulatory power (the 'Brussels effect') continues.</li>
<li><b>Non-tariff barriers:</b> EU deforestation rules (EUDR), the due diligence directive, strict sanitary standards and data rules (GDPR adequacy).</li>
<li>CBAM costs remain; the MFN clause only matches what others get.</li>
<li>Domestic pressure on carmakers, wine and spirits, and dairy (dairy is excluded).</li>
<li>No investment chapter, so investor protection depends on a future treaty.</li>
<li>Ratification risk in the European Parliament (human rights, environment debates).</li>
<li>Low MSME use of FTAs (rules of origin, compliance costs).</li></ul>
</div>
<div class='box'><b>Way forward:</b> early ratification; an FTA help desk and standards support for MSMEs; conclude the investment and GI agreements quickly; mutual recognition of standards and conformity tests; data adequacy talks; use the Trade and Technology Council for semiconductors and clean tech; strengthen CCTS so carbon credits count against CBAM.</div>

<h2>6. Static background</h2>
<ul><li><b>EU:</b> 27 members. Trade policy is an exclusive EU competence, negotiated by the Commission and approved by the Council and Parliament.</li>
<li><b>CBAM:</b> a carbon levy on imports of iron and steel, aluminium, cement, fertilisers, electricity and hydrogen. Reporting began in Oct 2023; payments from 2026.</li>
<li><b>CCTS:</b> India's carbon market, notified in 2023 under the Energy Conservation Act, 2001 (amended 2022), run by the Bureau of Energy Efficiency.</li>
<li><b>India's other recent deals:</b> UAE CEPA (2022), Australia ECTA (2022), EFTA TEPA (2024, $100 bn investment pledge), UK CETA (2025), Canada CEPA (concluded Dec 2026).</li>
<li><b>India–EU Trade and Technology Council</b> (2022): the EU's second such council, after the one with the US.</li></ul>

<h2>7. Practice</h2>
<h3>Prelims-type</h3>
""" + mcq([
("In which year did India and the EU first begin negotiating a trade agreement (the BTIA)?","2007 (suspended 2013, relaunched June 2022)."),
("Under the India–EU FTA, which issue is handled through an MFN-type assurance?","The EU's Carbon Border Adjustment Mechanism (CBAM)."),
("Which two agreements are being negotiated separately from the India–EU FTA?","The Investment Protection Agreement and the Geographical Indications Agreement."),
("CBAM covers which products?","Iron and steel, aluminium, cement, fertilisers, electricity, hydrogen."),
("What is the car quota for the EU under the FTA?","1 lakh petrol or diesel cars a year, rising to 1.6 lakh over 10 years; EV concessions start from year 5."),
]) + """
<h3>Mains question (250 words)</h3>
<p class='q'>The India–EU FTA has been hailed as the 'mother of all deals'. Examine its significance for India's trade and climate interests, and the challenges in realising its benefits.</p>
<div class='box'><b>Answer outline:</b> <b>Intro:</b> signed Dec 16, 2026 after nearly two decades; 2 billion people, about 25% of world GDP, 20 chapters. <b>Significance:</b> 93.6% of export value duty-free, labour-intensive and marine gains, 144 services sub-sectors and mobility, CBAM MFN plus CCTS link, compulsory licensing kept, diversification and strategic autonomy. <b>Challenges:</b> asymmetric timing, EU non-tariff barriers (EUDR, CSDDD, GDPR), CBAM costs, no investment chapter, ratification, low MSME use. <b>Way forward:</b> MSME support, mutual recognition, data adequacy, BIT and GI deals, TTC. <b>Conclusion:</b> it lays the foundation of a new partnership; the gains depend on handling standards and implementation, not just tariffs.</div>
""" + sources([
"The Hindu, Delhi, 20 Dec 2026, p.16 (FAQ: 'What is the mother of all deals with the EU?'); The Hindu, 18 Dec 2026; 19 Dec 2026, p.13 (bank branches)",
"https://yourstory.com/2026/12/india-and-eu-seal-historic-fta-after-nearly-two-decades",
"https://openthemagazine.com/india/quick-take-why-is-the-india-eu-trade-deal-called-the-mother-of-all-trade-deals-seven-things-to-know",
"https://www.indianchemicalnews.com/policy/lite/india-and-eu-sign-landmark-free-trade-agreement-33040",
"https://www.commerce.gov.in/wp-content/uploads/2026/01/Factsheet-on-India-EU-trade-deal-27.1.2026.pdf",
"https://pib.gov.in/PressReleasePage.aspx?PRID=2219065",
"https://www.alvarezandmarsal.com/node/91521",
"https://www.shankariasparliament.com/blogs/pdf/indiaeuropean-union-free-trade-agreement-fta",
"https://policy.trade.ec.europa.eu/eu-trade-relationships-country-and-region/countries-and-regions/india/eu-india-agreements_en"]))

for name, html in [("G20_Doral_Declaration_2026", g20), ("India_Canada_CEPA_2026", can), ("India_EU_FTA_2026", eu)]:
    p = OUT / f"{name}.html"; p.write_text(html, encoding='utf-8')
    subprocess.run(['python3', str(pathlib.Path(__file__).resolve().parent / 'print_pdf.py'), f'file://{p}', str(OUT / f"{name}.pdf")], check=True)
    print(name, subprocess.run(['pdfinfo', str(OUT / f"{name}.pdf")], capture_output=True, text=True).stdout.split('Pages:')[1].split()[0])
