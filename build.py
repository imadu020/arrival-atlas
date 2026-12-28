#!/usr/bin/env python3
"""Arrival Atlas — static site generator. Run: python3 build.py
Colour: hard royal blue #0066FF on pure white, ink black — the arrivals-board arrow.
Host (planned): arrival-atlas.pages.dev
PLAIN RULES: this site never files a form for anyone and never charges for anything.
It tells travellers which digital arrival form a country wants, when their personal
filing window opens and closes, what it officially costs (free, with one Aruba fee
exception stated plainly), and the ONE official government address to file on.
Every fact carries a source and a checked-on date. Information only — not immigration advice."""
import json, os, datetime

BASE = "https://arrival-atlas.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "23 December 2026"
BUILD_DATE = datetime.date.today().isoformat()  # sitemap lastmod + schema dateModified for this rebuild
INDEXNOW_KEY = "98690a281261e1d07929251c68a59e48"
ACCENT = "#0066FF"

LOGO = ('<svg width="30" height="30" viewBox="0 0 64 64" aria-hidden="true">'
        '<path d="M32 2C19 2 9 12 9 24.5 9 40 32 62 32 62 32 62 55 40 55 24.5 55 12 45 2 32 2Z" fill="#0066FF"/>'
        '<path d="M32 13v20M23 25l9 9 9-9" stroke="#fff" stroke-width="6.5" '
        'fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')

NAV = [("/", "Home"), ("/forms/", "All Forms"), ("/compare/", "Compare"),
       ("/trips/", "Trip Plans"), ("/tools/", "Tools"), ("/#my-trips", "My Trips"), ("/changes/", "What Changed"), ("/official-links/", "Official Links"),
       ("/faq/", "FAQ")]

SISTERS = [
    ("ETA Atlas", "E", "#FFD500", "https://eta-atlas.pages.dev/?ref=arrival-atlas", "Every electronic travel authorisation (ETIAS, ETA, ESTA) checked for your trip"),
    ("Travel Rules Wire", "T", "#00695C", "https://travel-rules-wire.pages.dev/?ref=arrival-atlas", "Travel rule changes, logged and dated as they happen"),
    ("Work-Abroad Finder", "W", "#283593", "https://work-abroad-finder.pages.dev/?ref=arrival-atlas", "Official work-abroad schemes matched to your passport and age"),
    ("UAE Fines Hub", "U", "#BF360C", "https://uae-fines-hub.pages.dev/?ref=arrival-atlas", "UAE visa status, overstay fines and exit rules in plain words"),
    ("CanIPackIt", "C", "#AD1457", "https://canipackit.pages.dev/?ref=arrival-atlas", "Food &amp; customs packing checker"),
    ("CertRoute", "C", "#C62828", "https://certroute.pages.dev/?ref=arrival-atlas", "Vaccine certificate checker"),
]

# ---------------------------------------------------------------- forms
# window_days = stated window length in days (None = no fixed window). open_days (optional) =
# how many days before arrival the window actually opens when the official rule counts the
# submission/arrival day inside the stated window (e.g. MDAC & SGAC: a 3-day window counting
# the submission/arrival day opens 2 days before arrival — ICA example: 30 June arrival files
# from 28 June; MDAC example: 10 December arrival files from 8 December). Checker data emits
# open_days as wd so displayed windows match the official examples exactly.
# req: required | optional | pilot.  citizen: files | exempt (for the destination's own citizens).
FORMS = [
 dict(slug="thailand-tdac", name="TDAC", full="Thailand Digital Arrival Card", country="Thailand", region="Southeast Asia",
      req="required", status="Required — paper card abolished", since="1 May 2025",
      status_line="Mandatory for every foreign arrival since 1 May 2025, when it replaced the paper TM6 card.",
      window_days=3, open_days=2, window_text="Within the 3 days before arrival, including the arrival day",
      cost="Free", citizen="exempt", checked="8 December 2026",
      official="https://tdac.immigration.go.th", official_label="tdac.immigration.go.th",
      operator="Thailand Immigration Bureau",
      who="Every non-Thai national entering Thailand by air, land or sea — tourists, business travellers, everyone. Thai citizens do not file it.",
      need="Your passport, your flight (or other travel) details, and the address of where you will stay in Thailand.",
      steps=["Wait until your window opens — the form only accepts arrivals within the next 3 days.",
             "File only on tdac.immigration.go.th. It is free; there is no payment step.",
             "Submit and save the confirmation with its QR code on your phone.",
             "Show the QR code at immigration if asked. One TDAC covers one arrival — a new trip needs a new one."],
      notes=["In March 2026 Thai Immigration said at least 10% of foreign arrivals had registered through fraudulent TDAC websites. Any site charging for a TDAC is not the government.",
             "The TDAC is not a visa. Your visa or visa-exemption rules still decide whether you can enter and how long you can stay.",
             "If you cannot file online, kiosks at the airport are the official backup — but filing ahead is faster."],
      source="Thailand Immigration Bureau — official TDAC portal and FAQ, read 4 December 2026",
      faq=[("Is the TDAC really free?", "Yes. The official portal's own title says 'No Fees Required'. If a website asks you to pay to submit a TDAC, you are on an unofficial site."),
           ("When exactly can I file my TDAC?", "Within the 3 days before you arrive, counting the arrival day itself. You cannot file earlier — the form will not accept a later arrival date."),
           ("Do I need a TDAC if I only transit Thailand?", "If you stay in the international transit area and do not pass immigration, no. If you enter Thailand — even for one night — yes.")]),
 dict(slug="malaysia-mdac", name="MDAC", full="Malaysia Digital Arrival Card", country="Malaysia", region="Southeast Asia",
      req="required", status="Required for foreign visitors", since="1 January 2024",
      status_line="Compulsory for foreign citizens since 1 January 2024 — file it for every visit, however short.",
      window_days=3, open_days=2, window_text="Within the 3 days before arrival, including the submission day",
      cost="Free", citizen="exempt",
      official="https://imigresen-online.imi.gov.my/mdac/main", official_label="imigresen-online.imi.gov.my",
      operator="Immigration Department of Malaysia",
      who="All foreign citizens entering Malaysia. Exempt: Singapore citizens, diplomatic and official passport holders, Malaysian permanent residents and long-term pass holders, and holders of certain Brunei, Thai and Indonesian border documents.",
      need="Your passport, your travel dates and flight details, and your address in Malaysia.",
      steps=["File within 3 days before you arrive — earlier submissions are not accepted.",
             "Use only the official MDAC page on imigresen-online.imi.gov.my. It is free.",
             "Submit and keep the confirmation — some travellers are asked for the MDAC PIN or email at the gate.",
             "File a fresh MDAC for every entry into Malaysia."],
      notes=["The MDAC is an arrival registration, not a visa — it does not change how long you may stay.",
             "Singapore citizens are the big exemption: they enter without an MDAC.",
             "Look-alike 'MDAC' sites charge fees for this free form. The official address is on imi.gov.my."],
      source="Immigration Department of Malaysia — MDAC pages, read 4 December 2026",
      faq=[("Do Singaporeans need an MDAC?", "No. Singapore citizens are exempt from the MDAC. Almost every other foreign visitor must file one."),
           ("How much does the MDAC cost?", "Nothing. It is free on the official Immigration Department site. A charge means you are on a commercial copy."),
           ("Can I file the MDAC a week ahead?", "No. The window is the 3 days before arrival, counting the submission day itself — for example, a 10 December arrival can be filed from 8 December. Set a reminder for that day instead.")]),
 dict(slug="singapore-sgac", name="SG Arrival Card", full="SG Arrival Card with Electronic Health Declaration", country="Singapore", region="Southeast Asia",
      req="required", status="Required — with health declaration", since="March 2020 (electronic health declaration); permanent replacement for the paper card",
      status_line="Every visitor files it online before arrival — it carries Singapore's electronic health declaration.",
      window_days=3, open_days=2, window_text="Within the 3 days before arrival, including the arrival day",
      cost="Free", citizen="files", checked="8 December 2026",
      official="https://eservices.ica.gov.sg/sgarrivalcard", official_label="eservices.ica.gov.sg",
      operator="Immigration & Checkpoints Authority (ICA), Singapore",
      who="All travellers arriving in Singapore, including Singapore citizens and residents, must submit the SG Arrival Card. The only exemptions are travellers transiting without clearing immigration, and Singapore residents entering via the Woodlands and Tuas land checkpoints.",
      need="Your passport, your trip details, and your answers to the health declaration questions.",
      steps=["File within the 3 days before arrival, including the arrival day.",
             "Use the official ICA e-service or the MyICA Mobile app only — both are free.",
             "Submit and keep the acknowledgement email; your declaration is linked to your passport.",
             "File a new SG Arrival Card for each trip — and note it is not a visa."],
      notes=["The SG Arrival Card is the most impersonated form in this list after the TDAC: ICA repeatedly warns about fee-charging copies.",
             "Filing the card does not grant entry — it is a declaration, and the usual visa rules for your passport still apply.",
             "Transiting airside at Changi without clearing immigration? Then no card is needed."],
      source="Immigration & Checkpoints Authority (ICA) — SG Arrival Card pages and media release, read 8 December 2026",
      faq=[("Is the SG Arrival Card a visa?", "No. It is an arrival and health declaration. Whether you need a visa for Singapore depends on your passport, separately."),
           ("What does the SG Arrival Card cost?", "Nothing — it is free on ICA's official e-service and app. Sites charging for it are unofficial."),
           ("Do I file it if I am only changing planes at Changi?", "Only if you clear immigration. Airside transit passengers do not file it.")]),
 dict(slug="indonesia-all-indonesia", name="All Indonesia", full="All Indonesia Arrival Card", country="Indonesia", region="Southeast Asia",
      req="required", status="Required — everyone, citizens included", since="1 October 2025",
      status_line="Mandatory since 1 October 2025 — one application combining immigration, customs, health and quarantine declarations.",
      window_days=3, window_text="From 3 days before arrival",
      cost="Free", citizen="files",
      official="https://allindonesia.imigrasi.go.id", official_label="allindonesia.imigrasi.go.id",
      operator="Directorate General of Immigration, Indonesia",
      who="Every arriving passenger — foreigners and Indonesian citizens alike. It replaced the separate immigration arrival card, the electronic customs declaration and the health pass.",
      need="Your passport, your flight details, your address in Indonesia, and your customs and health declaration answers.",
      steps=["Start from 3 days before you arrive — the application opens then.",
             "File only on allindonesia.imigrasi.go.id or the official All Indonesia app. It is free.",
             "Complete all four parts: immigration, customs, health and quarantine.",
             "Save the QR code you receive — you will show it on arrival."],
      notes=["Bali's separate tourist levy (IDR 150,000) is a different payment on a different official system — do not confuse it with this free arrival card, and do not pay it to a 'arrival card' site.",
             "Because citizens file too, 'I live here' is not an exemption — Indonesian passport holders complete it as well.",
             "One application per traveller, per arrival."],
      source="Directorate General of Immigration (imigrasi.go.id) and DDTCNews reporting of the 1 October 2025 mandate, read 4 December 2026",
      faq=[("Do Indonesian citizens need All Indonesia?", "Yes. The card is mandatory for arriving passengers of every nationality, including Indonesians."),
           ("Is All Indonesia the same as the Bali levy?", "No. The arrival card is free. Bali's IDR 150,000 tourist levy is separate, regional, and paid through Bali's own official channel."),
           ("What did All Indonesia replace?", "Three separate filings: the paper arrival card, the electronic customs declaration (e-CD) and the SATUSEHAT health pass.")]),
 dict(slug="philippines-etravel", name="eTravel", full="Philippines eTravel", country="Philippines", region="Southeast Asia",
      req="required", status="Required — arrivals and Filipino departures", since="December 2022 (paper cards phased out 2023)",
      status_line="The one registration for arriving passengers of any nationality — and for Filipinos when they depart.",
      window_days=3, window_text="Within 72 hours before arrival (or departure)",
      cost="Free", citizen="files",
      official="https://etravel.gov.ph", official_label="etravel.gov.ph",
      operator="Republic of the Philippines — Bureau of Immigration and partner agencies",
      who="All arriving passengers and crew of any nationality, plus departing Filipino passengers. Foreign diplomats, 9(e) visa holders and diplomatic or official passport holders are exempt.",
      need="Your passport, your flight details, your address in the Philippines, and your customs and health answers.",
      steps=["Register within 72 hours before your arrival (or, for Filipinos, before departure).",
             "Use only etravel.gov.ph — registration is free and there is no app you must pay for.",
             "Save the QR code generated at the end; you will present it on arrival.",
             "Register again for every trip — the QR code is per journey."],
      notes=["eTravel combines the arrival card, customs declaration and health declaration into one QR code.",
             "Fake eTravel sites and paid 'assistance' offers are common — the official registration costs nothing.",
             "Arriving by sea? eTravel covers air and sea passengers."],
      source="eTravel official portal (etravel.gov.ph) and Bureau of Immigration guidance, read 4 December 2026",
      faq=[("Is eTravel free?", "Yes. Registration on etravel.gov.ph costs nothing. Anyone charging you is a third party."),
           ("Who files eTravel?", "Every arriving passenger, whatever their passport — and Filipino citizens also file it when they leave the Philippines."),
           ("How early can I register?", "The window opens 72 hours before your arrival or departure. Earlier registrations are not possible.")]),
 dict(slug="cambodia-e-arrival", name="Cambodia e-Arrival", full="Cambodia e-Arrival (CeA)", country="Cambodia", region="Southeast Asia",
      req="required", status="Required at international airports", since="1 July 2024",
      status_line="Replaced the paper arrival card, immigration form and customs form with one online filing.",
      window_days=7, window_text="Within 7 days before arrival",
      cost="Free", citizen="files", checked="8 December 2026",
      official="https://www.arrival.gov.kh", official_label="arrival.gov.kh",
      operator="General Department of Immigration, Cambodia",
      who="All travellers arriving by air at Cambodia's international airports, including Cambodian nationals. The e-Arrival is filed in addition to — not instead of — your visa or e-visa, where your passport needs one.",
      need="Your passport, a photo, your flight details and your address in Cambodia.",
      steps=["File within 7 days before you arrive.",
             "Use only arrival.gov.kh or the official Cambodia e-Arrival app. Filing is free.",
             "Complete the arrival, customs and health sections and save your QR code.",
             "Show the QR code at immigration on arrival."],
      notes=["The e-Arrival does not replace the visa: most visitors still need the e-visa or a visa on arrival, which is a separate step with its own fee.",
             "The system launched at Phnom Penh in July 2024 and extended to the other international airports.",
             "Tablets are available at the airport if you could not file in advance — but filing ahead is the fast lane."],
      source="Cambodia e-Arrival official portal (arrival.gov.kh), read 8 December 2026",
      faq=[("Does the e-Arrival replace my Cambodia visa?", "No. It replaces the paper forms only. Your visa or e-visa is still required if your nationality needs one."),
           ("How much is the Cambodia e-Arrival?", "Free. The visa has a fee; the arrival form does not."),
           ("When does the window open?", "7 days before arrival — the widest window in Southeast Asia.")]),
 dict(slug="taiwan-twac", name="TWAC", full="Taiwan Online Arrival Card (TWAC)", country="Taiwan", region="East Asia",
      req="required", status="Required — online only since October 2025", since="1 October 2025 (online-only)",
      status_line="Paper arrival cards were withdrawn in October 2025 — the online card is now the only route.",
      window_days=7, open_days=6, window_text="Within the 7 days before arrival, including the arrival day",
      cost="Free", citizen="exempt", checked="8 December 2026",
      official="https://twac.immigration.gov.tw", official_label="twac.immigration.gov.tw",
      operator="National Immigration Agency, Taiwan",
      who="Foreign visitors arriving in Taiwan who do not hold a Taiwan residence certificate. Travellers with an Alien Resident Certificate use the resident lanes instead.",
      need="Your passport, your flight and address details in Taiwan, and your occupation and travel purpose.",
      steps=["File online within the 7 days before arrival, including the arrival day — there is no paper card on the plane any more.",
             "Use only twac.immigration.gov.tw. The card is free.",
             "Submit and keep the confirmation; your record is matched to your passport at the gate.",
             "File one card per trip."],
      notes=["TWAC is not a visa and does not affect how long you may stay.",
             "Since the paper card was withdrawn, arriving without the online card means completing it at the airport — slower, and the official advice is to file before departure.",
             "The name to search for is 'TWAC' — Taiwan Arrival Card."],
      source="National Immigration Agency, Taiwan — TWAC portal and user manual, read 8 December 2026",
      faq=[("Is TWAC a visa?", "No. It is the arrival card, filed online. Visa rules for Taiwan are separate."),
           ("Can I still fill in a paper card on the plane?", "No — Taiwan withdrew the paper arrival card in October 2025. The online TWAC is the standard route."),
           ("What does TWAC cost?", "Nothing. File free on the National Immigration Agency's portal.")]),
 dict(slug="south-korea-e-arrival", name="e-Arrival Card", full="South Korea e-Arrival Card", country="South Korea", region="East Asia",
      req="optional", status="Optional — paper card still accepted", since="24 February 2025",
      status_line="An online alternative to the paper arrival card — filing ahead is faster, and a valid K-ETA usually replaces it, but a K-ETA holder entering on a visa must still submit it.",
      window_days=3, window_text="Within 3 days before arrival (Korea time)",
      cost="Free", citizen="exempt", checked="8 December 2026",
      official="https://www.e-arrivalcard.go.kr", official_label="e-arrivalcard.go.kr",
      operator="Korea Immigration Service, Ministry of Justice",
      who="Foreign arrivals in South Korea. You do not need one if you hold a valid K-ETA approval — unless you are entering on a visa, in which case you must still submit the e-Arrival Card — or a Korean residence card, or certain other statuses. Korean citizens never file it.",
      need="Your passport, your flight details and your address in Korea.",
      steps=["If you hold a valid K-ETA and are not entering on a visa, stop here — you are exempt from the arrival card. If you are entering on a visa, you must still submit the e-Arrival Card even with a valid K-ETA.",
             "Otherwise, file on e-arrivalcard.go.kr within 3 days before arrival, Korea time.",
             "Submit and keep the confirmation; a submitted card stays valid for 72 hours.",
             "Prefer paper? The paper arrival card is still handed out and accepted."],
      notes=["Do not confuse this free card with K-ETA, the paid travel authorisation (₩10,000) covered by our sister site ETA Atlas — they are different systems run by the same ministry.",
             "A submitted e-Arrival Card expires 72 hours after submission or when you clear immigration, whichever comes first.",
             "The paper card remains available, so this is the lowest-stakes form on this site — filing ahead simply speeds up the gate."],
      source="Korea Immigration Service — e-Arrival Card portal and guidance, read 8 December 2026",
      faq=[("Do I need the e-Arrival Card if I have a K-ETA?", "Usually no — a valid K-ETA approval exempts you from the arrival card. But if you are entering on a visa, you must still submit the e-Arrival Card even with a valid K-ETA."),
           ("Is the Korea e-Arrival Card mandatory?", "Not yet — the paper arrival card is still accepted. The online card is the faster option, not the only one."),
           ("How long is a submitted card valid?", "72 hours from submission, or until you pass immigration.")]),
 dict(slug="japan-visit-japan-web", name="Visit Japan Web", full="Visit Japan Web", country="Japan", region="East Asia",
      req="optional", status="Optional — recommended; paper cards still exist", since="November 2022",
      status_line="Not mandatory — but one QR code for immigration and customs makes it the fastest way into Japan.",
      window_days=None, window_text="No fixed window — register your trip any time before you travel",
      cost="Free", citizen="files", checked="8 December 2026",
      official="https://vjw.digital.go.jp", official_label="vjw.digital.go.jp",
      operator="Digital Agency, Government of Japan",
      who="Foreign visitors making a new entry to Japan, and Japanese citizens and re-entering residents for the customs declaration. It replaces the paper disembarkation card and the paper customs form with a single QR code.",
      need="Your passport, your flight details and your address in Japan. You register each trip separately.",
      steps=["Create your account and register the trip on Visit Japan Web before you fly.",
             "Enter your passport, itinerary and customs answers; the service issues one QR code per traveller.",
             "Save the QR code offline — you will show it at immigration and at the customs gates.",
             "No smartphone? The paper disembarkation and customs cards are still available on board."],
      notes=["Visit Japan Web is run by Japan's Digital Agency — file on the official service at vjw.digital.go.jp; the Digital Agency's official information page is at services.digital.go.jp/en/visit-japan-web/. Look-alike 'Japan arrival' services have no role here.",
             "The QR code covers both immigration and customs; families register each traveller, with children addable to a parent's account in the service's own rules.",
             "Tax-free shopping QR features exist in the same account, but they are optional extras, not entry requirements."],
      source="Digital Agency, Government of Japan — Visit Japan Web service pages, read 8 December 2026",
      faq=[("Is Visit Japan Web mandatory?", "No. It is optional but strongly recommended — the paper cards still exist as the fallback."),
           ("What does Visit Japan Web cost?", "Nothing. It is a free Japanese government service."),
           ("One QR code for the whole family?", "Each traveller gets their own QR code. Register everyone who is travelling.")]),
 dict(slug="china-arrival-card", name="Online Arrival Card", full="China Online Arrival Card Filling", country="China", region="East Asia",
      req="optional", status="Optional online — paper and on-site filling remain", since="20 November 2025",
      status_line="Since 20 November 2025 foreigners can fill in China's arrival card online before travel — at every port of entry.",
      window_days=None, window_text="No fixed window — fill it in online before you travel, or on arrival",
      cost="Free", citizen="exempt",
      official="https://s.nia.gov.cn/ArrivalCardFillingPC/", official_label="s.nia.gov.cn",
      operator="National Immigration Administration (NIA), China",
      who="Foreign nationals entering China. Seven categories are exempt from the arrival card entirely, including Foreign Permanent Resident ID holders, travellers transiting within 24 hours without leaving the port's restricted area, and those entering through fast lanes.",
      need="Your passport and entry details. The same form exists in the NIA 12367 app and the WeChat and Alipay mini-programs.",
      steps=["Before you travel, open the NIA's official filling page or the NIA 12367 app.",
             "Complete the entry information and submit — you will receive the electronic record for inspection.",
             "Could not file ahead? You can still fill it in at the port by QR code, on the self-service devices, or on the paper card.",
             "Nothing about this card changes your visa or visa-free transit position — it is the arrival record only."],
      notes=["The online option launched on 20 November 2025 across all Chinese ports of entry, per the NIA notices published by Chinese embassies worldwide.",
             "Direct 24-hour airside transit passengers are among the exempt — no card, online or paper.",
             "China's 240-hour visa-free transit policy is a separate system; the arrival card is filed by those entering under it too, unless an exemption applies."],
      source="National Immigration Administration (NIA) notices on online arrival-card filling, November–December 2025, read 4 December 2026",
      faq=[("Is China's online arrival card mandatory?", "No. Online filling is an option since 20 November 2025; paper cards and on-site devices remain available at the port."),
           ("Who is exempt from China's arrival card?", "Seven categories — including permanent-resident ID holders, 24-hour direct transit passengers who stay in the restricted area, group-visa travellers and transport crew."),
           ("Where do I fill it in?", "On the NIA's official site (s.nia.gov.cn), the NIA 12367 app, or the WeChat/Alipay mini-programs. It is free.")]),
 dict(slug="india-e-arrival", name="e-Arrival Card", full="India e-Arrival Card", country="India", region="South Asia",
      req="required", status="Required — paper card discontinued 1 April 2026", since="1 October 2025",
      status_line="The digital replacement for the paper disembarkation card — and since 1 April 2026, the only way to file it.",
      window_days=3, window_text="Within 72 hours before arrival — and not earlier",
      cost="Free", citizen="exempt", checked="8 December 2026",
      official="https://indianvisaonline.gov.in/earrival", official_label="indianvisaonline.gov.in",
      operator="Bureau of Immigration, Ministry of Home Affairs, India",
      who="Every foreign national entering India, on any visa type, and Overseas Citizen of India (OCI) cardholders. Indian citizens do not file it.",
      need="Your passport, visa details, flight information, purpose of visit and the address where you will stay in India.",
      steps=["Wait for the window: the form opens exactly 72 hours before your scheduled arrival.",
             "File on indianvisaonline.gov.in/earrival, the Bureau of Immigration site, or the Su-Swagatam app — all free.",
             "Submit and save the QR code confirmation.",
             "Show the QR code at immigration. One filing per arrival."],
      notes=["Paper disembarkation cards were permanently discontinued on 1 April 2026 after a six-month transition — there is no paper fallback at the airport desk any more.",
             "OCI cardholders must file the e-Arrival Card, like other foreign nationals.",
             "The e-Arrival Card is not a visa and grants no permission to enter — it is the arrival record that used to be the paper form."],
      source="Bureau of Immigration, India — e-Arrival Card portal and launch notices, read 8 December 2026",
      faq=[("Can I file India's e-Arrival Card a week early?", "No. The window is the 72 hours before arrival — earlier is not accepted, so set a reminder for 3 days out."),
           ("Is the India e-Arrival Card free?", "Yes, on all three official channels. A site asking for payment is not the government."),
           ("I am an OCI cardholder. Do I file it?", "Yes. OCI cardholders are required to file the e-Arrival Card, like other foreign nationals.")]),
 dict(slug="vietnam-pai", name="Pre-Arrival Information", full="Vietnam Pre-Arrival Information (PAI)", country="Vietnam", region="Southeast Asia",
      req="pilot", status="Pilot — rolling out airport by airport", since="15 April 2026",
      status_line="Vietnam's digital arrival card is in pilot: encouraged for arrivals at five pilot airports — Tan Son Nhat, Noi Bai, Da Nang, Cam Ranh and Phu Quoc — since the pilot began on 15 April 2026, expanding by airport.",
      window_days=3, window_text="Within 3 days before arrival",
      cost="Free", citizen="exempt", checked="8 December 2026",
      official="https://prearrival.immigration.gov.vn", official_label="prearrival.immigration.gov.vn",
      operator="Vietnam Immigration Department",
      who="Foreign arrivals at the five airports where the pilot is live: Tan Son Nhat (Ho Chi Minh City), Noi Bai (Hanoi), Da Nang, Cam Ranh and Phu Quoc. Travellers arriving elsewhere in Vietnam should check whether their airport has joined before relying on it.",
      need="Your passport, flight details and address in Vietnam.",
      steps=["Check whether your arrival airport is in the pilot — the five pilot airports are Tan Son Nhat, Noi Bai, Da Nang, Cam Ranh and Phu Quoc.",
             "File on prearrival.immigration.gov.vn within 3 days before arrival.",
             "Save your confirmation for the immigration desk.",
             "Arriving at a non-pilot airport? Expect the existing paper process there for now."],
      notes=["Vietnam is the moving target in this list: the pilot began as an encouragement, not a nationwide mandate, and coverage is expanding airport by airport.",
             "The PAI is separate from Vietnam's e-visa system — different site, different purpose.",
             "Because the rollout is live, re-check this page's checked-on date against your travel date."],
      source="Vietnam Immigration Department — pre-arrival portal and ministry notices, read 8 December 2026",
      faq=[("Is Vietnam's arrival card mandatory?", "Not nationwide yet. It is a pilot that started at Tan Son Nhat airport on 15 April 2026 and now covers five airports — Tan Son Nhat, Noi Bai, Da Nang, Cam Ranh and Phu Quoc; file it if your airport is covered."),
           ("Does the PAI replace the Vietnam e-visa?", "No. The e-visa is permission to enter; the PAI is the arrival declaration. Different systems."),
           ("What does the PAI cost?", "Nothing — it is a free government filing.")]),
 dict(slug="maldives-imuga", name="IMUGA", full="IMUGA Traveller Declaration", country="Maldives", region="South Asia",
      req="required", status="Required — arrival only", since="2021 (Traveller Declaration); mandatory for all travellers",
      status_line="Every traveller files the IMUGA declaration before arriving in the Maldives. The departure declaration was discontinued on 15 August 2024, so there is nothing to file when you leave.",
      window_days=4, window_text="No earlier than 96 hours before your flight",
      cost="Free", citizen="files", checked="8 December 2026",
      official="https://imuga.immigration.gov.mv", official_label="imuga.immigration.gov.mv",
      operator="Maldives Immigration",
      who="All travellers arriving in the Maldives, of every nationality — tourists, residents and Maldivian citizens alike. Arrival only: the departure declaration was discontinued on 15 August 2024.",
      need="Your passport, flight details, your resort or address in the Maldives, and a recent photo upload in the form's own format.",
      steps=["File no earlier than 96 hours before your flight to the Maldives.",
             "Use only imuga.immigration.gov.mv. The declaration is free.",
             "Complete the arrival declaration and save the QR code.",
             "You do not need to file anything when you leave — the departure declaration was discontinued on 15 August 2024."],
      notes=["The 96-hour window is the widest of the 'short window' forms — but filing earlier than that is not accepted.",
             "IMUGA is a declaration, not the visa: the Maldives' free 30-day visa on arrival is granted at the desk as before.",
             "Paid 'IMUGA services' exist — the official declaration costs nothing."],
      source="Maldives Immigration — IMUGA portal, read 8 December 2026",
      faq=[("How early can I file IMUGA?", "At most 96 hours (4 days) before your flight. Earlier submissions fall outside the window."),
           ("Do I file IMUGA when I leave the Maldives too?", "No. The departure declaration was discontinued on 15 August 2024 — IMUGA is an arrival-only declaration."),
           ("Is IMUGA free?", "Yes. File only on the Maldives Immigration portal.")]),
 dict(slug="laos-ldif", name="LDIF", full="Lao Digital Immigration Form", country="Laos", region="Southeast Asia",
      req="required", status="Required at the covered checkpoints — expanding", since="1 September 2025",
      status_line="Launched 1 September 2025 at four checkpoints — three airports and the First Friendship Bridge — and being extended during 2026.",
      window_days=3, window_text="Within 3 days before arrival — and again before departure",
      cost="Free", citizen="exempt",
      official="https://www.immigration.gov.la", official_label="immigration.gov.la",
      operator="Department of Immigration, Lao PDR",
      who="All foreign nationals and stateless travellers entering or leaving Laos through a covered checkpoint: Wattay (Vientiane), Luang Prabang and Pakse airports, and the First Lao-Thai Friendship Bridge. Other crossings still use paper while the rollout continues.",
      need="Your passport, your entry checkpoint and date, your address in Laos, and a passport photo upload with a verification selfie in the form.",
      steps=["Check your checkpoint is covered — the form lists the checkpoints it serves.",
             "File on immigration.gov.la within 3 days before arrival. It is free.",
             "Save the QR code the form issues — it is valid for that entry.",
             "File the departure form within 3 days before you leave Laos."],
      notes=["The LDIF is not a visa: most visitors still need the Lao eVisa, a visa on arrival or an embassy visa as well.",
             "Nationwide rollout to all checkpoints was announced for 2026 — if you cross at a small land border, confirm whether it has switched before you travel.",
             "Two filings per trip: arrival and departure."],
      source="Department of Immigration, Lao PDR — LDIF portal and launch notice, read 4 December 2026",
      faq=[("Does the LDIF replace my Laos visa?", "No. The form and the visa are two separate, both-required steps for most visitors."),
           ("Which Laos borders use the LDIF?", "It launched at Wattay, Luang Prabang and Pakse airports and the First Friendship Bridge, and is being extended to all checkpoints during 2026."),
           ("Do I file the LDIF when leaving Laos?", "Yes — a departure form within 3 days before you leave, at covered checkpoints.")]),
 dict(slug="new-zealand-nztd", name="NZTD", full="New Zealand Traveller Declaration", country="New Zealand", region="Oceania",
      req="required", status="Required — digital or paper", since="August 2023",
      status_line="Every arrival completes a declaration — online in the tightest window on this site, or on the paper form on arrival.",
      window_days=1, window_text="Submit within the 24 hours before your trip to New Zealand starts",
      cost="Free", citizen="files",
      official="https://www.travellerdeclaration.govt.nz", official_label="travellerdeclaration.govt.nz",
      operator="New Zealand Customs Service",
      who="Everyone arriving in New Zealand — including New Zealand and Australian citizens, and babies and children (a caregiver files for them). One declaration per traveller, per trip.",
      need="Your passport, flight details, contact information, your last 30 days of travel, and honest answers about what you are bringing in — food, medicines, tobacco, alcohol and cash of NZ$10,000 or more.",
      steps=["Start your declaration any time — you can save it and return with the emailed reference number.",
             "Submit it only inside the window: within 24 hours before your trip to New Zealand starts.",
             "Use travellerdeclaration.govt.nz or the official NZTD app. It is free and takes about 10 minutes.",
             "Nothing to print: the declaration is matched to your passport at the eGate or by the officer. Paper forms remain the fallback on arrival."],
      notes=["The NZTD is not the NZeTA. The NZeTA is the paid travel authority some passports need before boarding (see ETA Atlas); the NZTD is this free, per-trip declaration about you and your bags.",
             "Biosecurity answers carry real penalties: failing to declare a risk item can mean an instant NZ$400 fine.",
             "You can update a submitted declaration until you reach passport control."],
      source="New Zealand Customs Service — NZTD factsheet and travellerdeclaration.govt.nz, read 4 December 2026",
      faq=[("What is the difference between the NZTD and the NZeTA?", "The NZeTA is permission to travel, arranged days ahead and paid. The NZTD is the free arrival declaration about this trip and your luggage, submitted in the last 24 hours before departure."),
           ("Can I submit the NZTD a week early?", "You can start and save it, but you can only submit within 24 hours before your trip starts."),
           ("Do New Zealand citizens complete an NZTD?", "Yes — every traveller, citizens included, one per person.")]),
 dict(slug="papua-new-guinea-pngdac", name="PNGDAC", full="Papua New Guinea Digital Arrival Card (PNGDAC)", country="Papua New Guinea", region="Oceania",
      req="required", status="Required — every traveller, citizens included", since="1 October 2025",
      status_line="Replaced the paper incoming passenger card on 1 October 2025. Every traveller completes it, including PNG citizens and residents.",
      window_days=3, window_text="Up to 72 hours before arrival, including the arrival day",
      cost="Free", citizen="files", checked="23 December 2026",
      official="https://pngdac.ica.gov.pg", official_label="pngdac.ica.gov.pg",
      operator="Immigration and Citizenship Services Authority (ICSA), Papua New Guinea",
      who="Every traveller arriving in Papua New Guinea — visitors, PNG citizens and residents alike.",
      need="Your passport, your travel details and your declaration answers. One submission can cover one person or a group.",
      steps=["File up to 72 hours before you arrive, including the arrival day.",
             "Use only pngdac.ica.gov.pg. The card is free.",
             "Choose a submission for one person or for a group, enter your information, review and submit.",
             "Show your passport and the confirmation (by email or download) to the immigration officer on arrival."],
      notes=["The PNGDAC is not a visa: if your passport needs a visa for Papua New Guinea, you still need one.",
             "No card before you travelled? Self-service kiosks at Jacksons International Airport, Port Moresby, run the same card — filing ahead is faster.",
             "Details changed? You can update your card until you show it to the immigration officer."],
      source="Immigration and Citizenship Services Authority (icsa.gov.pg) — Digital Arrival Card page, read 23 December 2026",
      faq=[("Do PNG citizens complete the PNGDAC?", "Yes. Every traveller completes it, including PNG citizens and residents."),
           ("Is the PNGDAC free?", "Yes. File free on pngdac.ica.gov.pg. A site charging for it is not the government."),
           ("Can one PNGDAC cover my group?", "Yes. The official site lets you submit for one person or for a group.")]),
 dict(slug="cuba-dviajeros", name="D'Viajeros", full="D'Viajeros Online Form", country="Cuba", region="Caribbean",
      req="required", status="Required for every entry", since="January 2023 (paper forms abolished)",
      status_line="Cuba's combined immigration, health and customs form — filed online before every entry.",
      window_days=3, window_text="Within 72 hours before arrival",
      cost="Free", citizen="files",
      official="https://dviajeros.mitrans.gob.cu", official_label="dviajeros.mitrans.gob.cu",
      operator="Ministry of Transport / Customs, Cuba",
      who="Every traveller entering Cuba, of any nationality — the form replaced the paper immigration and customs cards entirely.",
      need="Your passport, flight details, your address in Cuba, and your health and customs declarations.",
      steps=["File within 72 hours before you arrive.",
             "Use only dviajeros.mitrans.gob.cu. The form is free.",
             "Submit and save the QR code — airlines and immigration both check it.",
             "File a fresh form for every entry to Cuba."],
      notes=["D'Viajeros is not the visa or e-visa: Cuba's entry permission is a separate requirement handled through its own channels.",
             "The QR code is checked before boarding by many airlines — file before you get to the airport.",
             "Timing sources differ: some sources say within 7 days, GOV.UK says within 72 hours. File within 72 hours before arrival to satisfy both.",
             "The form asks customs questions too, so answer the goods questions as carefully as the immigration ones."],
      source="D'Viajeros official portal (dviajeros.mitrans.gob.cu); GOV.UK Cuba entry requirements updated 25 September 2026 — read 20 December 2026",
      faq=[("Is D'Viajeros a visa?", "No. It is the arrival form. Cuba's visa or e-visa requirement is separate."),
           ("When do I fill in D'Viajeros?", "Within the 72 hours before your arrival in Cuba."),
           ("What does D'Viajeros cost?", "Nothing — the official form is free.")]),
 dict(slug="dominican-republic-eticket", name="e-Ticket", full="Dominican Republic e-Ticket", country="Dominican Republic", region="Caribbean",
      req="required", status="Required — entry and exit", since="2021 (paper forms abolished)",
      status_line="One free form covers your entry and your exit — every traveller, every trip.",
      window_days=None, window_text="No fixed window — complete it before check-in, for entry and again for exit",
      cost="Free", citizen="files",
      official="https://eticket.migracion.gob.do", official_label="eticket.migracion.gob.do",
      operator="Dirección General de Migración, Dominican Republic",
      who="All travellers entering or leaving the Dominican Republic, of any nationality, including residents and citizens.",
      need="Your passport, flight details and your address in the Dominican Republic; the form generates one QR code covering the immigration, customs and health declarations.",
      steps=["Complete the e-Ticket before check-in for your flight in.",
             "Use only eticket.migracion.gob.do — the form is free, and airlines verify the QR code.",
             "Save the QR code for arrival.",
             "Before you fly home, complete the exit e-Ticket the same way."],
      notes=["Paid 'e-Ticket' services advertise heavily against this free form — the official one costs nothing and takes minutes.",
             "One application can include the people travelling with you in the form's own family/group flow.",
             "The e-Ticket replaced the paper immigration and customs cards in 2021."],
      source="Dirección General de Migración — e-Ticket portal, read 4 December 2026",
      faq=[("Is the Dominican Republic e-Ticket free?", "Yes. Any charge comes from a third-party service, not the government."),
           ("Do I need the e-Ticket to leave as well?", "Yes — the form covers both entry and exit; complete it again before your departure flight."),
           ("When should I complete it?", "Before check-in. There is no early window to wait for — do it once your flights are confirmed.")]),
 dict(slug="aruba-ed-card", name="TRIP Aruba", full="TRIP Aruba Travel Authorization (replaced the ED Card)", country="Aruba", region="Caribbean",
      req="required", status="Required — TRIP Aruba replaced the ED Card on 15 December 2026; $20 sustainability fee inside", since="TRIP Aruba launched 15 December 2026, replacing the ED Card; sustainability fee since 1 July 2024",
      status_line="TRIP Aruba at trip.aw replaced the ED Card on 15 December 2026. The form is free — Aruba collects a real US$20 sustainability fee through the same official portal. Old edcardaruba.aw stays available 15–31 December 2026 and redirects to TRIP on 1 January 2027; valid ED Cards are accepted to 7 January 2027.",
      window_days=7, window_text="Within 7 days before arrival",
      cost="Form free + US$20 sustainability fee (air arrivals; repeat travellers re-entering within one year of their last visit are exempt)",
      citizen="exempt", checked="20 December 2026",
      official="https://trip.aw", official_label="trip.aw",
      operator="Government of Aruba (DIMAS / Immigration Aruba)",
      who="Every visitor travelling to Aruba, including sea arrivals, of any age — each traveller, infants included, needs their own TRIP Aruba authorization. Aruba residents are exempt from the sustainability fee, and the fee itself applies to air arrivals only.",
      need="Your passport, flight details and accommodation address — and a payment card for the sustainability fee if it applies to you.",
      steps=["File within 7 days before arrival, only on trip.aw (the old edcardaruba.aw redirects there from 1 January 2027).",
             "Complete TRIP Aruba — the form itself is free. A TRIP authorization is valid 1 year for multiple visits if the fee was paid.",
             "Pay the US$20 sustainability fee in the same portal if you are an air arrival aged 8 or over; repeat travellers re-entering within one year of their last visit are exempt, and the system recognises your passport on later visits.",
             "Keep the confirmation — your 'qualifier' status is checked by the airline."],
      notes=["Transition: edcardaruba.aw remains available 15–31 December 2026, redirects to TRIP on 1 January 2027, and valid ED Cards are accepted to 7 January 2027.",
             "Children under 8 do not pay the sustainability fee (they still need TRIP Aruba), and cruise passengers are exempt from the fee because it applies to air arrivals only.",
             "The fee appears on statements as 'Aruba Wastewater' — that is the genuine processing account, not a scam.",
             "Middlemen charge $80–100 to 'process' this form. The only official total is $20, or nothing if you are exempt."],
      source="Aruba.com official tourism — TRIP Aruba launch replacing ED Card, read 20 December 2026 (https://www.aruba.com/us/news/aruba-introduces-trip-aruba-new-travel-authorization-system-replaces-ed-card); AWSS sustainability fee policy",
      faq=[("How much does TRIP Aruba cost?", "The form is free. Most air visitors aged 8+ also pay a US$20 sustainability fee in the official portal; repeat travellers re-entering within one year of their last visit are exempt. Anything above $20 is a middleman."),
           ("Do children pay the sustainability fee?", "Children under 8 are exempt from the fee but still need their own TRIP Aruba authorization."),
           ("I already have a valid ED Card. Is it still accepted?", "Yes — valid ED Cards are accepted to 7 January 2027. The old edcardaruba.aw site redirects to trip.aw on 1 January 2027."),
           ("I am visiting Aruba again. Do I pay the fee twice?", "Not if you re-enter within one year of your last visit — repeat travellers within that year are exempt, and the portal recognises your passport number.")]),
 dict(slug="curacao-di-card", name="DI Card", full="Curaçao Digital Immigration Card", country="Curaçao", region="Caribbean",
      req="required", status="Required for international visitors", since="2019 (online ED card); digital-first since 2023",
      status_line="Every international visitor completes the DI Card online before travelling to Curaçao.",
      window_days=7, window_text="Within 7 days before departure",
      cost="Free", citizen="exempt", checked="20 December 2026",
      official="https://dicardcuracao.com", official_label="dicardcuracao.com",
      operator="Curaçao immigration authorities / Curaçao Tourist Board portal",
      who="All international (non-resident) visitors to Curaçao, each traveller individually. Residents use their own documentation instead.",
      need="Your passport, flight details and your accommodation address in Curaçao.",
      steps=["Complete the DI Card within 7 days before departure. Complete it at least 24 hours ahead only if you intend to use the eGates / Curaçao Express Pass.",
             "Use only dicardcuracao.com. The card is free.",
             "Submit and keep the confirmation email with your details.",
             "Complete one card per traveller, per trip."],
      notes=["The DI Card replaced the paper immigration card handed out on flights to Curaçao.",
             "It is an immigration form only — it does not change Curaçao's visa rules for the nationalities that need one.",
             "You can register up to 1 hour before arrival per the DI Card FAQ — but fill it in before the airport: the confirmation is part of a smooth arrival, and airline staff may ask for it."],
      source="Curaçao Digital Immigration Card official portal + FAQ (dicardcuracao.com) and curacao.com, read 20 December 2026",
      faq=[("Is the Curaçao DI Card free?", "Yes. The official card costs nothing."),
           ("When do I complete the DI Card?", "Within 7 days before departure. The 24-hour point applies only if you intend to use the eGates / Curaçao Express Pass — it is not a general deadline."),
           ("Who does not need a DI Card?", "Curaçao residents travelling on their resident documentation. Visitors all file it.")]),
 dict(slug="barbados-travel-form", name="Immigration & Customs Form", full="Barbados Online Immigration & Customs Form", country="Barbados", region="Caribbean",
      req="required", status="Required — kiosks on arrival as backup", since="2019",
      status_line="Barbados moved its arrival and customs card online — file before you fly, or use the airport kiosks.",
      window_days=3, window_text="Within 72 hours before arrival",
      cost="Free", citizen="files",
      official="https://www.travelform.gov.bb", official_label="travelform.gov.bb",
      operator="Barbados Immigration Department",
      who="All travellers arriving in Barbados, visitors and returning residents alike.",
      need="Your passport, flight details, your address in Barbados and your customs answers.",
      steps=["File within 72 hours before arrival on travelform.gov.bb.",
             "Submit and note the confirmation — it speeds up your processing on arrival.",
             "Missed the window? Self-service kiosks in the arrivals hall run the same form.",
             "File one form per traveller per trip."],
      notes=["The online form replaced the paper ED card previously handed out on flights to Barbados.",
             "The form is free; there is no official 'fast track' version sold by anyone.",
             "Keep your answers consistent with your customs declaration — the same form carries both."],
      source="Barbados Immigration Department — travelform.gov.bb, read 4 December 2026",
      faq=[("Is the Barbados travel form free?", "Yes — file free on the government's travelform.gov.bb."),
           ("What if I forget to file before flying?", "The same form is available on self-service kiosks in the arrivals hall. Filing ahead is faster."),
           ("When does the window open?", "72 hours before arrival.")]),
 dict(slug="jamaica-c5", name="C5", full="Jamaica C5 — Immigration & Customs Form", country="Jamaica", region="Caribbean",
      req="required", status="Required — paper card replaced September 2023", since="1 September 2023",
      status_line="Mandatory since 1 September 2023, when the online C5 replaced Jamaica's paper immigration and customs declaration.",
      window_days=30, window_text="Up to 30 days before arrival",
      cost="Free", citizen="files", checked="23 December 2026",
      official="https://enterjamaica.gov.jm", official_label="enterjamaica.gov.jm",
      operator="Passport, Immigration and Citizenship Agency (PICA) and Jamaica Customs",
      who="All passengers arriving in Jamaica by air or cruise ship — visitors, residents and Jamaicans returning home, children included.",
      need="Your passport details exactly as they appear in your passport, your flight or cruise details, where you will stay in Jamaica, and your customs answers (luggage, packages shipped, goods and cash).",
      steps=["File up to 30 days before you arrive — the widest window in this atlas.",
             "Use only enterjamaica.gov.jm. The C5 is free; there is no payment step.",
             "Complete the immigration and customs sections and check your name and passport number before you submit.",
             "Save the confirmation on your phone and show it on arrival. One C5 per traveller, per trip."],
      notes=["Jamaica's Minister of National Security and the Jamaica Tourist Board have warned against websites that charge to complete the C5. The official form costs nothing.",
             "The C5 is not a visa. Whether your passport needs a visa for Jamaica is a separate rule.",
             "The customs half matters: declare goods, food and cash as the form asks — a false customs declaration carries penalties."],
      source="Passport, Immigration and Citizenship Agency — Electronic C5 portal (enterjamaica.gov.jm), read 23 December 2026; Jamaica Tourist Board C5 guidance (free, up to 30 days)",
      faq=[("Is the Jamaica C5 form free?", "Yes. File free only at enterjamaica.gov.jm. A site charging you is not the government."),
           ("How early can I file the C5?", "Up to 30 days before you arrive — earlier than any other form in this atlas."),
           ("Do Jamaicans returning home file the C5?", "Yes. All arriving passengers file it, including residents and returning Jamaicans.")]),
]

FRM = {f["slug"]: f for f in FORMS}

# ---------------------------------------------------------------- card types
# Structured type data per form (23 Dec 2026), derived honestly from each
# guide's verified prose above + FORGOT_TIER fallback. covers = what the one
# filing declares; direction = entry only vs entry+exit.
CARD_TYPES = {
 "thailand-tdac": ("Digital arrival card", ["Immigration"], "Entry only"),
 "malaysia-mdac": ("Digital arrival card", ["Immigration"], "Entry only"),
 "singapore-sgac": ("e-Arrival card + health declaration", ["Immigration", "Health"], "Entry only"),
 "indonesia-all-indonesia": ("Declaration bundle", ["Immigration", "Customs", "Health", "Quarantine"], "Entry only"),
 "philippines-etravel": ("Declaration bundle", ["Immigration", "Customs", "Health"], "Entry + Filipino departure"),
 "cambodia-e-arrival": ("e-Arrival card", ["Immigration", "Customs", "Health"], "Entry only"),
 "taiwan-twac": ("Online arrival card", ["Immigration"], "Entry only"),
 "south-korea-e-arrival": ("e-Arrival card", ["Immigration"], "Entry only"),
 "japan-visit-japan-web": ("Digital arrival + customs", ["Immigration", "Customs"], "Entry only"),
 "china-arrival-card": ("Online arrival card", ["Immigration"], "Entry only"),
 "india-e-arrival": ("e-Arrival card", ["Immigration"], "Entry only"),
 "vietnam-pai": ("Pre-arrival information", ["Immigration"], "Entry only (pilot airports)"),
 "maldives-imuga": ("Traveller declaration", ["Immigration"], "Entry only"),
 "laos-ldif": ("Digital immigration form", ["Immigration"], "Entry + exit"),
 "new-zealand-nztd": ("Traveller declaration", ["Customs", "Biosecurity"], "Entry only"),
 "papua-new-guinea-pngdac": ("Digital arrival card", ["Immigration"], "Entry only"),
 "cuba-dviajeros": ("Declaration bundle", ["Immigration", "Health", "Customs"], "Entry only"),
 "dominican-republic-eticket": ("e-Ticket (entry + exit)", ["Immigration", "Customs", "Health"], "Entry + exit"),
 "aruba-ed-card": ("Travel authorization + arrival form", ["Immigration"], "Entry only"),
 "curacao-di-card": ("DI card (digital immigration)", ["Immigration"], "Entry only"),
 "barbados-travel-form": ("Immigration & customs form", ["Immigration", "Customs"], "Entry only"),
 "jamaica-c5": ("C5 immigration + customs declaration", ["Immigration", "Customs"], "Entry only"),
}
# Family/group lines only where the guide data supports them; default is the
# honest one-per-traveller rule + check the official site.
FAMILY_NOTE = {
 "japan-visit-japan-web": "Each traveller gets their own QR code. Children can be added to a parent's account in the official service's own rules.",
 "new-zealand-nztd": "One declaration per traveller, babies and children included — a caregiver files for them.",
 "aruba-ed-card": "Each traveller needs their own TRIP Aruba authorization, infants included. Children under 8 do not pay the sustainability fee.",
 "dominican-republic-eticket": "One application can include the people travelling with you in the official form's family/group flow.",
 "papua-new-guinea-pngdac": "The official site lets you submit for one person or for a group.",
 "indonesia-all-indonesia": "One application per traveller, per arrival — children included.",
 "jamaica-c5": "One C5 per traveller, per trip — children included. The form asks how many family members are with you.",
}
FAMILY_DEFAULT = "One filing per traveller is the default, children included. Check the official site for a group or family option before you start."
# Transit lines only where the guide data supports them.
TRANSIT_NOTE = {
 "thailand-tdac": "Staying in the international transit area without passing immigration: no TDAC. Entering Thailand, even for one night: file it.",
 "singapore-sgac": "Airside transit at Changi without clearing immigration: no SG Arrival Card. Clearing immigration: file it.",
 "china-arrival-card": "Direct 24-hour airside transit without leaving the port's restricted area is exempt from the arrival card.",
}
TRANSIT_DEFAULT = "Staying airside without passing immigration usually needs no card. Clearing immigration — bags, hotel, self-transfer — means you are an arrival. Confirm the transit rule on the official site."
# Edit/correct lines only where the guide data supports them.
EDIT_NOTE = {
 "thailand-tdac": "The official TDAC site lets you update most details. Where a field cannot be changed, submit a fresh form so the latest valid submission is used.",
 "new-zealand-nztd": "You can update a submitted NZTD until you reach passport control.",
 "papua-new-guinea-pngdac": "You can update your PNGDAC until you show it to the immigration officer.",
}
EDIT_DEFAULT = "Check the official site for an update option first. If a field cannot be changed and the site accepts a new filing, submit a fresh correct form, then tell the immigration officer on arrival."

# ---------------------------------------------------------------- changes log
CHANGES = [
 ("23 December 2026", "Arrival Atlas adds Jamaica C5 and Papua New Guinea PNGDAC guides",
  "Two verified forms joined the atlas: Jamaica's free C5 immigration/customs declaration (up to 30 days before arrival, enterjamaica.gov.jm) and Papua New Guinea's free PNGDAC (up to 72 hours before arrival, pngdac.ica.gov.pg, citizens included).",
  "PICA Jamaica; ICSA Papua New Guinea"),
 ("15 December 2026", "Aruba replaces the ED Card with TRIP Aruba",
  "TRIP Aruba at trip.aw launched 15 December 2026 replacing the ED Card. The old edcardaruba.aw stays available to 31 December, redirects to TRIP on 1 January 2027, and valid ED Cards are accepted to 7 January 2027. The US$20 sustainability fee for non-resident air arrivals (under-8 exempt) continues inside the portal.",
  "Aruba.com official tourism"),
 ("15 July 2026", "Taiwan widens the TWAC filing window to 7 days",
  "Taiwan's National Immigration Agency widened the TWAC filing window from 3 days to 7 days: you can now file within the 7 days before arrival, including the arrival day.",
  "National Immigration Agency, Taiwan"),
 ("1 April 2026", "India abolishes the paper disembarkation card",
  "After a six-month transition, India's paper arrival form was permanently discontinued. Every foreign national and OCI cardholder now files the free e-Arrival Card online within 72 hours before arrival.",
  "Bureau of Immigration, India"),
 ("15 April 2026", "Vietnam starts its digital arrival card pilot",
  "Vietnam began encouraging foreign arrivals at Ho Chi Minh City's Tan Son Nhat airport to file the Pre-Arrival Information online — the first step of an airport-by-airport rollout.",
  "Vietnam Immigration Department"),
 ("March 2026", "Thailand: at least 10% of arrivals used fraudulent TDAC sites",
  "Thai Immigration said at least one in ten foreign arrivals had registered through fake TDAC websites charging for the free form — the clearest measurement yet of arrival-form scams.",
  "Thailand Immigration Bureau, reported March 2026"),
 ("20 November 2025", "China opens online arrival-card filling at all ports",
  "Foreigners can now fill in China's arrival card online before travel through the NIA website, the 12367 app and mini-programs. Paper cards and on-site devices remain as fallbacks.",
  "National Immigration Administration, China"),
 ("1 October 2025", "Indonesia's All Indonesia card becomes mandatory",
  "One application replaced Indonesia's paper arrival card, electronic customs declaration and health pass — for every arriving passenger, citizens included.",
  "Directorate General of Immigration, Indonesia"),
 ("1 October 2025", "Taiwan withdraws the paper arrival card",
  "Taiwan's arrival card went online-only: the TWAC replaced the paper card handed out on flights.",
  "National Immigration Agency, Taiwan"),
 ("1 September 2025", "Laos launches the LDIF at four checkpoints",
  "The Lao Digital Immigration Form started at Wattay, Luang Prabang and Pakse airports and the First Friendship Bridge, with a nationwide extension announced for 2026.",
  "Department of Immigration, Lao PDR"),
 ("1 May 2025", "Thailand's TDAC replaces the TM6 paper card",
  "Every foreign arrival to Thailand began filing the free Thailand Digital Arrival Card online within 3 days before arrival.",
  "Thailand Immigration Bureau"),
 ("1 July 2024", "Aruba adds its US$20 sustainability fee",
  "Aruba began collecting a US$20 sustainability fee through the official ED Card portal for air arrivals, with children under 8 exempt and repeat travellers re-entering within one year of their last visit exempt. The form itself stayed free.",
  "Government of Aruba"),
 ("15 August 2024", "Maldives discontinues the departure declaration",
  "Maldives Immigration discontinued the IMUGA departure Traveller Declaration with effect from 15 August 2024. IMUGA is now arrival only — there is nothing to file when you leave the Maldives.",
  "Maldives Immigration"),
 ("1 January 2024", "Malaysia makes the MDAC compulsory",
  "Foreign visitors to Malaysia began filing the free Malaysia Digital Arrival Card within 3 days before every arrival. Singapore citizens are exempt.",
  "Immigration Department of Malaysia"),
]

HOME_FAQ = [
 ("What is a digital arrival card?", "It is the online replacement for the paper arrival card you used to fill in on the plane. A growing list of countries — Thailand, Malaysia, India, Indonesia and more — now want it filed online before you arrive, inside a short window — most open 1 to 7 days before arrival, Jamaica up to 30 days, and three have no fixed window. It is a declaration about you and your trip, not a visa."),
 ("Are arrival cards really free?", "Yes — every official arrival form on this site is free, with one honest exception: Aruba's form is free but its official portal also collects a US$20 sustainability fee from most air visitors. If any other site asks you to pay for an arrival form, you are on an unofficial site."),
 ("Why do the windows matter so much?", "Because most forms cannot be filed early. Thailand, Malaysia, Singapore, India and others only accept filings inside the last 3 days before arrival, and New Zealand only inside the last 24 hours before your trip starts. File too early and the form rejects you; forget, and you are completing it in the arrivals hall. Our checker works out your exact window from your arrival date."),
 ("Is an arrival card the same as a visa or an ETA?", "No. A visa or travel authorisation (ESTA, ETIAS, UK ETA) is permission to travel, arranged first. An arrival card is a declaration you file afterwards, close to the trip, about this specific journey and what you are bringing. Many trips need both — our sister site ETA Atlas covers the authorisations."),
 ("How do I know I am on the official form?", "Check the address against our official links page: real arrival forms live on government domains (immigration.go.th, ica.gov.sg, gov.in, gov.kh, govt.nz and similar). Then check the price: free. A payment step for the form itself means you are somewhere else."),
]

FAQ_PAGE = HOME_FAQ + [
 ("Do I need an arrival form if I am only transiting?", "Usually not, if you stay in the international transit area and never pass immigration. The moment you clear immigration — to collect bags, change airports or sleep in a hotel — you are an arrival, and the form applies."),
 ("What happens if I arrive without filing?", "It depends on the country. Some still have paper fallbacks or airport kiosks (Japan, Korea, New Zealand, Barbados); others have abolished paper entirely (Thailand, India, Taiwan, Cuba, the Dominican Republic) and you will complete the form at the airport under time pressure — or, where airlines check, you may be stopped before boarding."),
 ("Can I file one form for my whole family?", "Mostly no: the default is one filing per traveller, children included (New Zealand and Aruba say so explicitly). A few systems let a parent add children inside their own flow — each form's page here states its own rule."),
 ("Is Arrival Atlas a government website?", "No. Arrival Atlas is an independent guide. We never file forms and never charge anything — we show you the form you need, your filing window, and the one official government address to file on."),
]

# ---------------------------------------------------------------- trips
TRIPS = [
 dict(slug="southeast-asia", name="The Southeast Asia Loop", route="Thailand · Malaysia · Singapore · Indonesia",
      lede="The classic four-country loop runs on four different arrival forms — and all four open exactly 3 days before each arrival. The trick is not the forms; it is filing each one in the right 3-day slice of a moving trip.",
      stops=["thailand-tdac", "malaysia-mdac", "singapore-sgac", "indonesia-all-indonesia"],
      tips=["All four windows are 3 days — so on a two-week loop you will file four times, once before each border, not once before the trip.",
            "Singapore citizens skip the MDAC; Indonesian citizens do not skip All Indonesia. The citizen rules differ per form — the checker asks.",
            "Every one of these forms is free. On this loop especially, ignore any site that offers to 'bundle' your arrival cards for a fee."],
      faq=[("Can I file all four forms before I leave home?", "Only if your whole loop fits inside 3 days. Each form's window is tied to that country's arrival date, so forms for later stops open later — file each one 3 days before you cross that border."),
           ("Which of these forms is also a visa?", "None of them. They are arrival declarations; your visa position for each country is separate.")]),
 dict(slug="east-asia", name="East Asia: Japan, Korea, Taiwan, China", route="Japan · South Korea · Taiwan · China",
      lede="East Asia mixes one hard requirement with three soft ones. Taiwan's card is mandatory and online-only; Japan's and China's are optional-but-faster; Korea's is optional — and is usually covered if you hold a K-ETA, unless you enter on a visa.",
      stops=["taiwan-twac", "japan-visit-japan-web", "south-korea-e-arrival", "china-arrival-card"],
      tips=["Sort your K-ETA position first (see ETA Atlas): a valid K-ETA usually removes Korea's arrival card from your list — unless you are entering on a visa, in which case you must still file the e-Arrival Card.",
            "Taiwan is the one hard deadline here — paper cards were withdrawn in October 2025, so there is nothing to fill in on the plane.",
            "Japan's Visit Japan Web has no window at all: register the trip whenever your flights are final, and keep the QR code offline."],
      faq=[("Which East Asia form can get me stuck?", "Taiwan's TWAC — it is mandatory and online-only. The others all keep a paper or on-site fallback."),
           ("Do I need both a K-ETA and an arrival card for Korea?", "Usually no — a valid K-ETA exempts you from the arrival card, unless you are entering on a visa, in which case you must still file it. Without a K-ETA, file the free e-Arrival Card within 3 days — or take the paper card on board.")]),
 dict(slug="south-asia-pacific", name="South Asia & the Pacific", route="India · Maldives · New Zealand",
      lede="Three forms, three very different clocks: India's window is exactly 72 hours and not a minute earlier, the Maldives gives you 96 hours, and New Zealand gives you just 24 — before your trip even starts.",
      stops=["india-e-arrival", "maldives-imuga", "new-zealand-nztd"],
      tips=["India punishes early birds: the e-Arrival Card cannot be filed more than 72 hours ahead. Put it in the calendar, not on today's to-do list.",
            "The Maldives form here is arrival only — IMUGA's departure declaration was discontinued on 15 August 2024, so there is nothing to file when you leave.",
            "New Zealand's 24-hour window runs from when your trip starts, not when you land — for a long-haul arrival that can mean filing before a connecting flight."],
      faq=[("Why did India's form reject my filing?", "Almost certainly the window: it opens exactly 72 hours before your scheduled arrival and not earlier. Wait, then file."),
           ("Is the NZTD the same as the NZeTA?", "No — the NZeTA is the paid travel authority (ETA Atlas covers it). The NZTD is the free per-trip declaration with the 24-hour window.")]),
 dict(slug="caribbean", name="The Caribbean Set", route="Cuba · Dominican Republic · Aruba · Curaçao · Barbados · Jamaica",
      lede="Six island forms, all free — with one honest exception. Aruba's portal collects a real US$20 sustainability fee alongside its free form, which is exactly the crack that $80–100 middleman sites widen.",
      stops=["cuba-dviajeros", "dominican-republic-eticket", "aruba-ed-card", "curacao-di-card", "barbados-travel-form", "jamaica-c5"],
      tips=["Departure forms in this atlas's set: the Dominican Republic e-Ticket is needed again when you leave, the Philippines eTravel covers departing Filipino passengers, and Laos's LDIF is filed again before departure.",
            "In Aruba, know the number before you start: $20 total, under-8s exempt, and repeat travellers re-entering within one year of their last visit are exempt. Any other figure means you have left the official portal.",
            "Cuba's D'Viajeros QR is checked by airlines before boarding — file it at home, not in the check-in queue."],
      faq=[("Which Caribbean form costs money?", "Only Aruba's, and only the sustainability fee inside the official form: US$20 for most air arrivals, with repeat travellers re-entering within one year of their last visit exempt. The forms themselves — all six — are free."),
           ("Do cruise passengers file these?", "Island-hopping by ship is handled through the cruise line's manifests in most cases; Aruba's sustainability fee explicitly exempts cruise passengers. Flying in is when these forms are yours to file.")]),
]

TRIP = {t["slug"]: t for t in TRIPS}

DIRECTORY = [
    ("Study & Scholarships", [
        ("ScholarPath", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students"),
        ("Scholarship Deadline Wire", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship deadlines, dated"),
        ("Meritwala", "https://meritwala.pages.dev", "MDCAT merit calculator"),
        ("GradeHisab", "https://gradehisab.pages.dev", "GPA &amp; CGPA calculator"),
        ("Typing Test Hub", "https://typingtesthub.pages.dev", "Typing speed test &amp; courses"),
        ("FundsProof", "https://fundsproof.pages.dev", "Proof-of-funds calculator for visas"),
    ]),
    ("Travel & Visas", [
        ("ETA Atlas", "https://eta-atlas.pages.dev", "ETA, ESTA &amp; ETIAS checker"),
        ("Arrival Atlas", "https://arrival-atlas.pages.dev", "Digital arrival forms guide"),
        ("Travel Rules Wire", "https://travel-rules-wire.pages.dev", "Travel rules, dated changes"),
        ("Descent Atlas", "https://citizenship-atlas.pages.dev", "Citizenship by descent checker"),
        ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Work abroad by passport &amp; age"),
        ("UAE Fines Hub", "https://uae-fines-hub.pages.dev", "UAE fines &amp; overstay costs"),
        ("Gulf Settlement Wire", "https://gulf-settlement-wire.pages.dev", "Gulf gratuity &amp; settlement rights"),
        ("PaperChain", "https://paperchain.pages.dev", "Apostille &amp; attestation chain builder"),
        ("CanIPackIt", "https://canipackit.pages.dev", "Food &amp; customs packing checker"),
        ("Family Rights Atlas", "https://family-rights-atlas.pages.dev", "Spouse &amp; dependant rights abroad"),
        ("CertRoute", "https://certroute.pages.dev", "Vaccine certificate checker"),
    ]),
    ("Creator Tools", [
        ("CreatorFlow", "https://creatorsflow-ai.pages.dev", "Free tools for YouTubers"),
        ("SubtitleFlow", "https://subtitleflow-ai.pages.dev", "Subtitle tools &amp; converters"),
        ("Creator Money Wire", "https://creator-money-wire.pages.dev", "YouTube pay &amp; policy news"),
        ("YT Earnings", "https://yt-earnings.pages.dev", "YouTube money calculator"),
        ("PriceMyDeal", "https://pricemydeal.pages.dev", "Brand-deal price calculator"),
        ("CutMint", "https://cutmint.pages.dev", "Auto video editor in your browser"),
        ("SoundMint", "https://soundmint-b7t.pages.dev", "Beat maker &amp; voice studio"),
        ("ToonMint", "https://toonmint.pages.dev", "Cartoon &amp; animation maker"),
        ("PhotoMint", "https://photomint.pages.dev", "Photo editor &amp; ID photos"),
        ("GuestMint", "https://guestmint.pages.dev", "Record podcast guests remotely"),
        ("ClipMint", "https://clipmint-580.pages.dev", "Shorts clipping & captions service"),
    ]),
    ("Money & Pakistan Tools", [
        ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax calculator"),
        ("BijliHisab", "https://bijlihisab.pages.dev", "Electricity bill calculator"),
        ("PhoneHisab", "https://phonehisab.pages.dev", "Mobile PTA tax calculator"),
    ]),
    ("Everyday Tools", [
        ("Data File Workbench", "https://datafileworkbench.pages.dev", "Convert &amp; clean data files"),
        ("PDF Tools Hub", "https://pdftoolshub.pages.dev", "PDF tools in your browser"),
        ("Image Tools Hub", "https://imagetoolshub-38j.pages.dev", "Image tools in your browser"),
        ("Text Tools Hub", "https://texttoolshub.pages.dev", "Word counter &amp; text tools"),
        ("DraftMint", "https://draftmint.pages.dev", "Writing tools &amp; word finder"),
        ("Datemint", "https://datemint.pages.dev", "Age &amp; date calculators"),
        ("Qraftly", "https://qraftly.pages.dev", "QR code maker"),
        ("PehchanPhoto", "https://pehchanphoto.pages.dev", "ID photo maker"),
    ]),
    ("Fun & Entertainment", [
        ("Playpocket", "https://playpocket.pages.dev", "200 free browser games"),
        ("Dreamland", "https://dreamlandhd.pages.dev", "Free legal movies &amp; anime"),
        ("Dreamland Audio", "https://dreamland-audio.pages.dev", "Free audiobooks read aloud"),
        ("AniMint", "https://animint.pages.dev", "Anime charts, seasons &amp; manga"),
        ("Anime Watch-Order Wire", "https://anime-watch-order-wire.pages.dev", "Anime watch orders &amp; filler skips"),
        ("Whirlpop", "https://whirlpop.pages.dev", "Spin wheel &amp; name picker"),
        ("PartyMint", "https://partymint.pages.dev", "Multiplayer party games on phones"),
    ]),
    ("Hub", [
        ("WebMint", "https://webmintpk.pages.dev", "All our sites in one hub"),
    ]),
]

# ---------------------------------------------------------------- templates
# Design ported EXACTLY from Imad's Figma Make code (23 Dec 2026):
# figma-code/src/App.tsx + src/index.css. DM Sans body, Plus Jakarta Sans
# headings, ink/royal/deep/action/muted/line/mist tokens, shell 1256px,
# card radius 24, button min-h48 radius14, field h56 radius14.
# Facts/URLs/ads/analytics stay from this file's verified data above.
import html as _html

def esc(s):
    return _html.escape(str(s), quote=True)

FLAGS = {
    "thailand-tdac": "🇹🇭", "malaysia-mdac": "🇲🇾", "singapore-sgac": "🇸🇬",
    "indonesia-all-indonesia": "🇮🇩", "philippines-etravel": "🇵🇭",
    "cambodia-e-arrival": "🇰🇭", "taiwan-twac": "🇹🇼",
    "south-korea-e-arrival": "🇰🇷", "japan-visit-japan-web": "🇯🇵",
    "china-arrival-card": "🇨🇳", "india-e-arrival": "🇮🇳",
    "vietnam-pai": "🇻🇳", "maldives-imuga": "🇲🇻", "laos-ldif": "🇱🇦",
    "new-zealand-nztd": "🇳🇿", "cuba-dviajeros": "🇨🇺",
    "dominican-republic-eticket": "🇩🇴", "aruba-ed-card": "🇦🇼",
    "curacao-di-card": "🇨🇼", "barbados-travel-form": "🇧🇧",
    "jamaica-c5": "🇯🇲", "papua-new-guinea-pngdac": "🇵🇬",
}
def flag(f):
    return FLAGS.get(f["slug"], "🌐")

ICON_PATHS = {
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4 4"/>',
    "arrow": '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    "external": '<path d="M7 17 17 7M7 7h10v10"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4m8-4v4m-8 7h2m4 0h2m-8 3h2"/>',
    "shield": '<path d="M12 22s7-3 7-10V5l-7-3-7 3v7c0 7 7 10 7 10Z"/><path d="m9 12 2 2 4-4"/>',
    "list": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="m8 10 1 1 2-2m2 2h3m-8 5h8"/>',
    "help": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 4 2c-1 .7-1.5 1-1.5 2m0 3h.01"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "check": '<path d="m5 12 4 4L19 6"/>',
    "print": '<path d="M6 8V3h12v5m-12 9H3V8h18v9h-3"/><path d="M6 14h12v7H6z"/>',
    "lock": '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
}
def icon(name, size=20):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{ICON_PATHS[name]}</svg>')

NAV = [("All Forms", "/forms/"), ("Which Countries", "/which-countries-require-arrival-card/"),
       ("Tools", "/tools/"), ("Official Links", "/official-links/"), ("FAQ", "/faq/")]
NAV_DROPDOWNS = {
 "All Forms": [("list", "All Forms", "/forms/", "Every verified form by country."),
               ("compass", "Which Countries", "/which-countries-require-arrival-card/", "Who requires a form — master list."),
               ("list", "Compare All Forms", "/compare/", "Windows, costs, official sites."),
               ("list", "Compare Countries", "/compare-countries/", "Pick 2–3 side by side."),
               ("list", "Card Types", "/arrival-card-types/", "Digital, paper, ED, e-Ticket."),
               ("shield", "Official Links", "/official-links/", "One government address each.")],
 "Which Countries": [("compass", "Which Countries", "/which-countries-require-arrival-card/", "Answer in 10 seconds + table."),
               ("list", "All Forms", "/forms/", "Filter by region, type, cost."),
               ("list", "Compare Countries", "/compare-countries/", "Exact facts side by side."),
               ("compass", "Transit & Layover", "/transit-layover/", "Airside or entering?"),
               ("help", "Dual Citizens", "/dual-citizens/", "Citizen rule per form."),
               ("shield", "Airline Check-In", "/airline-check-in/", "Proof to show at check-in.")],
 "Tools": [("calendar", "When to File", "/tools/when-to-file/", "Exact first filing day."),
               ("shield", "Scam Checker", "/tools/scam-checker/", "Test any website address."),
               ("calendar", "Multi-Leg Planner", "/multi-leg-planner/", "Up to 6 stops, every window."),
               ("list", "Trip Checklist", "/tools/checklist/", "Printable filing schedule."),
               ("list", "Document Checklist", "/document-checklist/", "Have-ready list, tick + print."),
               ("calendar", "Deadline Countdown", "/deadline-countdown/", "Days to window open/close."),
               ("help", "Fix My Form", "/fix-my-form/", "Edit, correct, re-file."),
               ("help", "Forgot Arrival Card", "/forgot-arrival-card/", "Next step by country.")],
 "Official Links": [("shield", "Official Links", "/official-links/", "Government domains + windows."),
               ("shield", "Scam Checker", "/tools/scam-checker/", "Copycat verdict in seconds."),
               ("compass", "Which Countries", "/which-countries-require-arrival-card/", "Verified master list."),
               ("help", "Forgot your card?", "/forgot-arrival-card/", "File now, official site."),
               ("shield", "Airline Check-In", "/airline-check-in/", "Show your confirmation."),
               ("help", "Fix My Form", "/fix-my-form/", "Correct a mistake safely.")],
 "FAQ": [("help", "FAQ", "/faq/", "Short answers, checked facts."),
               ("help", "Arrival Card vs Visa", "/arrival-card-vs-visa/", "Three documents, three clocks."),
               ("shield", "Common Mistakes", "/common-mistakes/", "Avoid the real errors."),
               ("list", "Family & Group", "/family-group-filing/", "How many forms?"),
               ("calendar", "Departure & Customs", "/departure-and-customs-forms/", "Exit + customs + health."),
               ("calendar", "What Changed", "/changes/", "Dated, sourced log.")],
 "Scam Checker": [("shield", "Scam Checker", "/tools/scam-checker/", "Test any website address."),
               ("shield", "Official Links", "/official-links/", "The real government domains."),
               ("help", "Forgot your card?", "/forgot-arrival-card/", "File now, official site."),
               ("help", "Fix My Form", "/fix-my-form/", "Paid a copycat? Start here.")],
}
TOOLS = [
    ("calendar", "When to File", "/tools/when-to-file/", "Find your filing dates and set a reminder."),
    ("shield", "Scam Checker", "/tools/scam-checker/", "Check a website against official domains."),
    ("list", "Trip Checklist", "/tools/checklist/", "Plan your stops and print a trip pack."),
    ("help", "Forgot Arrival Card", "/forgot-arrival-card/", "Find the official next step for your trip."),
]
FIGMA_QUESTIONS = [
    ("Is an arrival card a visa?", "No. An arrival card does not replace a visa."),
    ("Does Arrival Atlas file my form?", "No. File directly on the government website."),
    ("Do I need an account?", "No. The checker is free and needs no passport details."),
    ("Is every arrival card free?", f"{len(FORMS) - 1} of the {len(FORMS)} cards here are free. Aruba is a US$20 exception."),
]
REQ_LABEL = {"required": "Required", "optional": "Optional — faster", "pilot": "Pilot — rolling out"}
ASSET_V = "logo23dec-v1"

def head(title, desc, path, extra="", robots="index, follow", canonical=True):
    # SEO head only (23 Dec audit): preview directives, self hreflang (single
    # en-GB version, so en-GB + x-default point at the canonical), preloads.
    if robots == "index, follow":
        robots = "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
    canonical_tag = (f'<link rel="canonical" href="{BASE}{path}">\n'
                     f'<link rel="alternate" hreflang="en-GB" href="{BASE}{path}">\n'
                     f'<link rel="alternate" hreflang="x-default" href="{BASE}{path}">') if canonical else ""
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="dns-prefetch" href="https://www.googletagmanager.com">
<link rel="preload" as="style" href="/assets/css/style.css?v={ASSET_V}">
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap">
<link rel="preload" as="image" type="image/svg+xml" href="/logo.svg?v={ASSET_V}" fetchpriority="high">
<script>document.documentElement.classList.add('js');</script>
<script src="/assets/js/motion.js?v={ASSET_V}" defer></script>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-DSLHNBLJFQ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-DSLHNBLJFQ');</script>
{canonical_tag}
<meta property="og:site_name" content="Arrival Atlas">
<meta property="og:locale" content="en_GB">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og-image.png?v={ASSET_V}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Arrival Atlas — digital arrival forms, filing windows and official links">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:url" content="{BASE}{path}">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}/og-image.png?v={ASSET_V}">
<meta name="twitter:image:alt" content="Arrival Atlas — digital arrival forms, filing windows and official links">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg?v={ASSET_V}">
<link rel="icon" href="/favicon.ico?v={ASSET_V}" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png?v={ASSET_V}">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v={ASSET_V}">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png?v={ASSET_V}">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v={ASSET_V}">
<link rel="manifest" href="/site.webmanifest?v={ASSET_V}">
<link rel="alternate" type="text/plain" href="/llms.txt" title="Arrival Atlas for AI assistants (llms.txt)">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style id="critical-nav">.brand img{{width:36px;height:36px;border-radius:11px;display:block}}.nav-dropdown{{opacity:0!important;visibility:hidden!important;pointer-events:none!important}}.nav-item:hover .nav-dropdown,.nav-item:focus-within .nav-dropdown{{opacity:1!important;visibility:visible!important;pointer-events:auto!important}}.nav-item.nav-closed .nav-dropdown{{opacity:0!important;visibility:hidden!important;pointer-events:none!important}}.mobile-nav[hidden],.mobile-sub[hidden]{{display:none!important}}</style>
<link rel="stylesheet" href="/assets/css/style.css?v={ASSET_V}">
{extra}</head>
"""

def brand(lazy=False):
    img_attrs = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    return (f'<a href="/" aria-label="Arrival Atlas home" class="brand">'
            f'<img src="/logo.svg?v={ASSET_V}" alt="" width="36" height="36" {img_attrs} class="brand-logo">'
            f'Arrival<span class="brand-atlas">Atlas</span></a>')

def header(current):
    def is_active(href):
        if current == "/" and href == "/forms/":
            return True
        if href == "/tools/" and current.startswith("/tools/"):
            return True
        if href == "/forms/" and current.startswith("/forms/"):
            return True
        return href == current
    def drop_items(label):
        return "".join(
            f'<a href="{href}" class="nav-drop-item" role="menuitem"><span class="tool-icon">{icon(ic, 18)}</span>'
            f'<span><strong>{esc(t)}</strong><small>{esc(x)}</small></span>{icon("arrow", 15)}</a>'
            for ic, t, href, x in NAV_DROPDOWNS.get(label, []))
    links = "".join(
        f'<div class="nav-item"><a href="{href}" class="nav-link{" is-active" if is_active(href) else ""}"'
        f'{" aria-current=\"page\"" if is_active(href) else ""} aria-haspopup="true" aria-expanded="false">'
        f'{label}{icon("chevron", 14)}</a>'
        f'<div class="nav-dropdown" role="menu" aria-label="{esc(label)} functions">{drop_items(label)}</div></div>'
        for label, href in NAV)
    def mobile_item(label, href):
        subs = "".join(
            f'<a href="{h}" class="mobile-sub-link"><span class="tool-icon">{icon(ic, 17)}</span>'
            f'<span><strong>{esc(t)}</strong><small>{esc(x)}</small></span></a>'
            for ic, t, h, x in NAV_DROPDOWNS.get(label, []))
        return (f'<div class="mobile-item"><div class="mobile-item-row">'
                f'<a href="{href}" class="mobile-main-link">{label}</a>'
                f'<button type="button" class="mobile-expand" aria-expanded="false" '
                f'aria-label="Show {esc(label)} functions">{icon("chevron", 18)}</button></div>'
                f'<div class="mobile-sub" hidden>{subs}</div></div>')
    mobile = "".join(mobile_item(label, href) for label, href in NAV)
    scam_drop = drop_items("Scam Checker")
    return f"""<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="shell header-in">
    {brand()}
    <nav aria-label="Main navigation" class="main-nav">{links}</nav>
    <button type="button" class="menu-btn" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu">{icon("menu")}</button>
    <div class="nav-item scam-item"><a href="/tools/scam-checker/" class="scam-pill" aria-haspopup="true" aria-expanded="false">{icon("shield", 17)} Scam Checker{icon("chevron", 14)}</a>
    <div class="nav-dropdown nav-dropdown-right" role="menu" aria-label="Scam Checker functions">{scam_drop}</div></div>
  </div>
  <nav id="mobile-nav" aria-label="Mobile navigation" class="shell mobile-nav" hidden>{mobile}</nav>
</header>
"""

def footer(ads=True, show=True):
    if not show:
        return f"""<script src="/assets/js/menu.js?v={ASSET_V}" defer></script>
</body>
</html>
"""
    ads_script = f'<script src="/assets/js/ads.js?v={ASSET_V}" defer></script>' if ads else ''
    links = "".join(
        f'<a href="{href}">{label}</a>' for label, href in [
            ("All forms", "/forms/"), ("Compare", "/compare/"), ("Trip plans", "/trips/"),
            ("Tools", "/tools/"), ("When to file", "/tools/when-to-file/"),
            ("Arrival card vs visa", "/arrival-card-vs-visa/"),
            ("Forgot your card?", "/forgot-arrival-card/"),
            ("Which countries?", "/which-countries-require-arrival-card/"),
            ("Official links", "/official-links/"), ("What changed", "/changes/"),
            ("Card Types", "/arrival-card-types/"), ("Transit & Layover", "/transit-layover/"),
            ("Family & Group", "/family-group-filing/"), ("Common Mistakes", "/common-mistakes/"),
            ("Departure & Customs", "/departure-and-customs-forms/"),
            ("FAQ", "/faq/"), ("About", "/about/"), ("Privacy", "/privacy/"),
            ("All our websites", "/about/#all-our-websites")])
    return f"""<footer class="site-footer">
  <div class="shell foot-in">
    <div class="foot-brand">{brand(lazy=True)}<p class="foot-note">Free checker. No account. No passport data. Facts checked {CHECKED}.</p></div>
    <nav aria-label="Footer" class="foot-nav">{links}</nav>
  </div>
</footer>
<script src="/assets/js/menu.js?v={ASSET_V}" defer></script>
{ads_script}
<noscript><nav aria-label="Trip plans"><a href="/trips/southeast-asia/">Southeast Asia Arrival Cards: TDAC, MDAC, SGAC, Indonesia</a><a href="/trips/east-asia/">East Asia Arrival Cards: Japan, Korea, Taiwan, China</a><a href="/trips/south-asia-pacific/">India, Maldives, NZ Arrival Cards</a><a href="/trips/caribbean/">Caribbean Arrival Cards: Cuba, Jamaica, Aruba</a></nav></noscript>
</body>
</html>
"""

# Ads: real Adsterra slots in Figma placeholder positions. Codes untouched
# in assets/js/ads.js; loader labels on fill, reserved height in CSS.
def ad_native():
    return '<aside class="ad-slot" data-slot="native" aria-label="Advertisement"></aside>\n'
def ad_300(slot="results"):
    return f'<aside class="ad-slot" data-slot="{slot}" aria-label="Advertisement"></aside>\n'
def ad_728():
    return '<aside class="ad-slot" data-slot="page-top" aria-label="Advertisement"></aside>\n'
def ad_end():
    return '<div class="ad-end">' + ad_728() + ad_300("page-bottom") + '</div>\n'

def faq_rows(items):
    rows = "".join(
        f'<details class="faq-item"><summary><span class="faq-q">{esc(q)}</span><span class="faq-chev">{icon("chevron", 18)}</span></summary><p>{a}</p></details>'
        for q, a in items)
    return f'<div class="card faq-card">{rows}</div>'

def faq_html(items, level=3):
    return faq_rows(items)

def section(title, inner, sid=""):
    id_attr = f' id="{sid}"' if sid else ""
    return f'<section class="section"{id_attr}><h2 class="section-title">{esc(title)}</h2>{inner}</section>'

def panel(title, tag, sub, inner, crumb=""):
    tag_html = f'<p class="page-tag">{esc(tag)}</p>' if tag else ""
    sub_html = f'<p class="page-sub">{esc(sub)}</p>' if sub else ""
    crumb_html = f'<p class="crumb">{crumb}</p>' if crumb else ""
    return f"""<main id="main" tabindex="-1" class="shell panel-main">
{crumb_html}<div class="card page-head-card"><div class="page-head-in">{tag_html}<h1 class="page-h1">{esc(title)}</h1>{sub_html}</div></div>
{inner}
</main>
"""

def badge(text, kind="neutral"):
    return f'<span class="badge badge-{kind}">{text}</span>'

def cost_short(f):
    # Full official cost text (Aruba fee conditions included) for tables/board.
    return f["cost"]
def cost_compact(f):
    return "Free" if f["cost"] == "Free" else "Form free + US$20 fee"

def cost_badge(f):
    if f["cost"] == "Free":
        return badge("Free", "official")
    return badge("US$20 fee", "early")

def window_short(f):
    slug = f["slug"]
    if slug == "new-zealand-nztd":
        return "Within 24 hours before your trip starts"
    if slug == "maldives-imuga":
        return "No earlier than 96 hours before your flight"
    if slug in ("india-e-arrival", "philippines-etravel", "cuba-dviajeros",
                "barbados-travel-form", "papua-new-guinea-pngdac"):
        return "Within 72 hours before arrival"
    if slug == "curacao-di-card":
        return "Within 7 days before departure"
    if slug == "dominican-republic-eticket":
        return "Entry + exit · before check-in"
    if slug == "laos-ldif":
        return "Within 3 days · entry + exit"
    if f["window_days"] is None:
        return "No fixed window"
    return f'Within {f["window_days"]} days'

def card_type(f):
    return CARD_TYPES.get(f["slug"], ("Digital arrival card", ["Immigration"], "Entry only"))
def covers_text(f):
    return " · ".join(card_type(f)[1])
def fallback_label(f):
    tier = FORGOT_TIER.get(f["slug"], FORGOT_DEFAULT)[0]
    return {"paper": "Paper card still accepted", "airport": "Airport kiosk / tablet backup",
            "none-stated": "No paper or kiosk fallback stated"}[tier]
def card_type_card(f):
    t, covers, direction = card_type(f)
    rows = [("Type", t), ("Covers", " · ".join(covers)), ("Direction", direction),
            ("If you forget", fallback_label(f))]
    cells = "".join(f'<div class="quick-item"><p class="quick-q">{esc(q)}</p><strong class="quick-a type-a">{esc(a)}</strong></div>' for q, a in rows)
    return f"""<section aria-label="Card type — {esc(f["name"])}" class="card quick-card type-card">
<p class="quick-title">Card type — {esc(f["country"])}</p>
<div class="quick-grid">{cells}</div>
<p class="muted">Not a visa or ETA. <a href="/arrival-card-types/">Compare card types</a> · <a href="/arrival-card-vs-visa/">Arrival card vs visa</a></p>
</section>"""

def official_button(f, label=None):
    if label is None:
        label = "Go to Official Site · FREE" if f["cost"] == "Free" else "Go to Official Site"
    return (f'<a href="{esc(f["official"])}" target="_blank" rel="noopener" '
            f'class="btn btn-primary">{esc(label)} {icon("external", 18)}</a>')

def official_box(f, with_country=False):
    head_line = ""
    if with_country:
        head_line = (f'<p class="official-country"><span aria-hidden="true">{flag(f)}</span> '
                     f'<strong>{esc(f["country"])}</strong> · {esc(f["name"])} · {esc(f["region"])}</p>')
    badge_text = "Official · Free" if f["cost"] == "Free" else "Official · US$20 fee"
    return f"""<div class="card official-box">
{head_line}{badge(icon("shield", 15) + " " + badge_text, "official")}
<strong class="domain">{esc(f["official_label"])}</strong>
<p class="muted">Window: {esc(f["window_text"])} · {esc(cost_short(f))}</p>
<p class="muted">Checked on: {esc(f.get("checked", CHECKED))} · {esc(f["operator"])}</p>
<p class="muted">File only on this exact address. {"The US$20 sustainability fee inside this portal is the only official charge." if f["cost"] != "Free" else "A payment step for the form means you are on a copycat site."}</p>
<div>{official_button(f)}</div>
</div>"""

SEARCH_ALIASES = {
 "thailand-tdac": "tailand thailnd tdac tm6", "malaysia-mdac": "malasia malayasia mdac",
 "singapore-sgac": "singapor singpore sgac sg arrival", "indonesia-all-indonesia": "indoneisa bali all indonesia",
 "philippines-etravel": "philipines phillippines etravel e-travel", "cambodia-e-arrival": "cambodai cea e-arrival",
 "taiwan-twac": "taiwn twac", "south-korea-e-arrival": "korea corea keta e-arrival",
 "japan-visit-japan-web": "japn visit japan web vjw", "china-arrival-card": "chian china arrival",
 "india-e-arrival": "indai e-arrival oci", "vietnam-pai": "vietanm viet nam pai pre-arrival",
 "maldives-imuga": "maldivs imuga traveller declaration", "laos-ldif": "lao ldif",
 "new-zealand-nztd": "new zealnd nztd nzealand traveller declaration",
 "papua-new-guinea-pngdac": "papua png pngdac new guinea", "cuba-dviajeros": "dviajeros d viajeros havana",
 "dominican-republic-eticket": "dominican eticket e-ticket punta cana",
 "aruba-ed-card": "trip aruba ed card edcard", "curacao-di-card": "curacao curasao di card",
 "barbados-travel-form": "barbadoes barbados travel form",
 "jamaica-c5": "jamacia jamaica c5 enterjamaica",
}
def country_card(f):
    paid = "paid" if f["cost"] != "Free" else "free"
    return f"""<a href="/forms/{f["slug"]}/" class="card country-card" data-region="{esc(f["region"])}" data-type="{esc(card_type(f)[0])}" data-cost="{paid}" data-req="{esc(f["req"])}" data-search="{esc((f["country"] + " " + f["name"] + " " + f["full"] + " " + f["region"] + " " + card_type(f)[0] + " " + SEARCH_ALIASES.get(f["slug"], "")).lower())}">
<span class="flag-tile" aria-hidden="true">{flag(f)}</span>
<span class="country-main"><strong class="country-name">{esc(f["country"])}</strong><span class="country-sub">{esc(f["name"])} · {esc(cost_compact(f))} · {esc(f["region"])}</span><span class="country-sub country-type">{esc(REQ_LABEL[f["req"]])} · {esc(window_short(f))}</span></span>
<span class="arrow-circle">{icon("arrow", 17)}</span></a>"""

def country_cards(forms):
    return '<div class="cards-3">' + "".join(country_card(f) for f in forms) + "</div>"

def tool_cards():
    cards = "".join(
        f'<a href="{href}" class="card tool-card"><div class="tool-top">'
        f'<span class="tool-icon">{icon(ic)}</span>{icon("arrow", 17)}</div>'
        f'<div><h3>{esc(title)}</h3><p>{esc(text)}</p></div></a>'
        for ic, title, href, text in TOOLS)
    return f'<div class="tools-grid">{cards}</div>'

def forms_data_js():
    return ("<script>window.FORMS=" + json.dumps(
        [{"slug": f["slug"], "name": f["name"], "full": f["full"], "country": f["country"],
          "flag": flag(f), "region": f["region"],
          "wd": f.get("open_days", f["window_days"]), "req": f["req"], "cost": f["cost"],
          "citizen": f["citizen"], "window_text": f["window_text"],
          "official": f["official"], "official_label": f["official_label"],
          "checked": f.get("checked", CHECKED), "operator": f["operator"],
          "type": card_type(f)[0], "covers": card_type(f)[1], "direction": card_type(f)[2],
          "family": FAMILY_NOTE.get(f["slug"], FAMILY_DEFAULT),
          "transit": TRANSIT_NOTE.get(f["slug"], TRANSIT_DEFAULT),
          "need": f["need"], "status": f["status"], "status_line": f["status_line"],
          "who": f["who"], "since": f["since"],
          "edit": EDIT_NOTE.get(f["slug"], EDIT_DEFAULT),
          "fallback": FORGOT_TIER.get(f["slug"], FORGOT_DEFAULT)[1]}
         for f in FORMS]) + ";</script>\n")

# Schema helpers (unchanged intent)
def faq_schema(items):
    import re as _re
    def plain(x):
        return _html.unescape(_re.sub(r"<[^>]+>", "", str(x))).strip()
    data = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "en-GB",
            "mainEntity": [{"@type": "Question", "name": plain(q),
                            "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in items]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def web_schema(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebPage", "@id": BASE + path + "#webpage",
            "name": name, "description": desc, "url": BASE + path,
            "inLanguage": "en-GB", "dateModified": BUILD_DATE,
            "primaryImageOfPage": {"@type": "ImageObject", "url": BASE + "/og-image.png", "width": 1200, "height": 630},
            "isPartOf": {"@type": "WebSite", "@id": BASE + "/#website", "name": "Arrival Atlas", "url": BASE + "/", "inLanguage": "en-GB",
                         "publisher": {"@type": "Organization", "@id": BASE + "/#organization", "name": "Arrival Atlas", "url": BASE + "/",
                                       "logo": {"@type": "ImageObject", "url": BASE + "/logo.png", "width": 512, "height": 512}}}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def crumbs_schema(items):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n,
                                 "item": BASE + u} for i, (n, u) in enumerate(items)]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def itemlist_schema(name, items):
    data = {"@context": "https://schema.org", "@type": "ItemList", "name": name, "inLanguage": "en-GB",
            "numberOfItems": len(items),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + u}
                                for i, (n, u) in enumerate(items)]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def howto_schema(f):
    import re as _re
    steps = [_re.sub(r"<[^>]+>", "", x) for x in f["steps"]]
    data = {"@context": "https://schema.org", "@type": "HowTo", "inLanguage": "en-GB",
            "name": f'How to fill the {f["name"]} ({f["country"]})',
            "description": f'File the {f["full"]} on the official site. Rule: {f["window_text"]}. Official cost: {f["cost"]}.',
            "step": [{"@type": "HowToStep", "position": i + 1, "text": t} for i, t in enumerate(steps)]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def webapp_schema(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebApplication", "@id": BASE + path + "#webapp", "name": name,
            "description": desc, "url": BASE + path, "inLanguage": "en-GB", "applicationCategory": "TravelApplication",
            "operatingSystem": "Any (web browser)", "image": BASE + "/og-image.png", "publisher": {"@type": "Organization", "name": "Arrival Atlas", "logo": {"@type": "ImageObject", "url": BASE + "/logo.png", "width": 512, "height": 512}},
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def website_schema():
    data = {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "/#website",
            "name": "Arrival Atlas", "alternateName": "Arrival Card Checker",
            "url": BASE + "/", "inLanguage": "en-GB",
            "description": "Free checker for digital arrival cards: which countries require one, exact filing windows and the one official government site per form.",
            "publisher": {"@type": "Organization", "@id": BASE + "/#organization", "name": "Arrival Atlas",
                          "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/logo.png", "width": 512, "height": 512}}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def checker_html(compact=True):
    chips = "".join(
        f'<button type="button" class="chip-btn{" is-selected" if f["slug"] == "thailand-tdac" else ""}" '
        f'data-slug="{f["slug"]}" aria-pressed="{"true" if f["slug"] == "thailand-tdac" else "false"}">'
        f'<span aria-hidden="true">{flag(f)}</span>{esc(f["country"])}</button>'
        for f in FORMS[:3])
    head_html = ""
    if compact:
        head_html = (f'<div class="checker-head"><h2 class="checker-title">Arrival card checker</h2>'
                     f'<span class="free-note">{icon("shield", 17)} Free · No account</span></div>')
    return f"""<div class="card checker-card" id="checker">
{head_html}
<form class="checker-form" id="ck-form-el">
  <div class="search-wrap">
    <label class="field-label" for="ck-search">Destination</label>
    <div class="search-box"><span class="search-icon">{icon("search", 19)}</span>
    <input id="ck-search" type="search" autocomplete="off" class="field" placeholder="Search countries · Thailand selected" aria-expanded="false" aria-controls="ck-suggestions"></div>
    <div id="ck-suggestions" class="suggestions" hidden></div>
    <select id="ck-form" class="visually-hidden" aria-hidden="true" tabindex="-1"></select>
  </div>
  <label class="field-label">Landing date<input id="ck-date" type="date" lang="en-GB" autocomplete="off" required class="field"></label>
  <button class="btn btn-primary check-btn" type="submit">Check dates {icon("arrow", 19)}</button>
</form>
<div class="chips" id="ck-chips">{chips}</div>
<label class="citizen-line"><input type="checkbox" id="ck-citizen"> <span id="ck-citizen-label">I am a citizen of Thailand</span></label>
<div id="ck-result" tabindex="-1" aria-live="polite"></div>
<div class="save-row" id="ck-save-row" hidden><button type="button" class="btn btn-secondary" id="ck-save">Save trip</button><span id="ck-save-msg" class="muted" aria-live="polite"></span></div>
</div>"""

def atlas_art():
    # Dotted globe from Figma App.tsx AtlasArt, generated server-side.
    import math
    land = [(176,107,78,44,.24),(205,162,42,60,-.48),(236,224,38,61,.24),
            (338,97,91,52,-.12),(308,153,46,48,.3),(359,168,47,32,-.5),
            (384,205,67,23,.28),(413,246,43,23,-.2)]
    dots = []
    for j in range(34):
        for i in range(48):
            x = 38 + i * 9.5; y = 18 + j * 9.5
            show = False
            for a, b, rx, ry, r in land:
                dx, dy = x - a, y - b
                v = ((dx * math.cos(r) + dy * math.sin(r)) / rx) ** 2 + \
                    ((dy * math.cos(r) - dx * math.sin(r)) / ry) ** 2
                if v < .91 + .12 * math.sin(i * 2 + j):
                    show = True; break
            if show:
                op = .31 + .24 * math.sin(i * .5 + j * .3) ** 2
                dots.append(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#8cbdff" opacity="{op:.3f}"/>')
    return f"""<svg viewBox="0 0 540 370" class="atlas-art" aria-hidden="true">
<defs><radialGradient id="planet"><stop stop-color="#097aff" stop-opacity=".5"/><stop offset="1" stop-color="#589bff" stop-opacity=".08"/></radialGradient>
<clipPath id="atlas-disc"><circle cx="287" cy="174" r="146"/></clipPath></defs>
<g fill="none" stroke="#a6ccff" stroke-opacity=".22">
<circle cx="287" cy="174" r="166" stroke-dasharray="2 7"/><circle cx="287" cy="174" r="146" fill="url(#planet)"/>
<ellipse cx="287" cy="174" rx="99" ry="146"/><ellipse cx="287" cy="174" rx="45" ry="146"/>
<ellipse cx="287" cy="174" rx="146" ry="45"/><ellipse cx="287" cy="174" rx="146" ry="99"/>
<path d="M141 174h292m-146-146v292"/></g>
<g clip-path="url(#atlas-disc)">{''.join(dots)}</g>
<path d="M104 238C134 160 254 100 342 120S465 208 441 244" fill="none" stroke="#9ecbff" stroke-width="1.35" stroke-dasharray="4 6"/>
<path d="M180 242c61 41 125 39 177-25" fill="none" stroke="#b4d5ff" stroke-width="1.3" stroke-dasharray="4 6"/>
{''.join(f'<g><circle cx="{x}" cy="{y}" r="9" fill="#95c5ff" opacity=".25"/><circle cx="{x}" cy="{y}" r="3.4" fill="#e6f3ff"/></g>' for x, y in [(104,238),(441,244),(180,242),(357,217)])}
<g transform="translate(330 101) rotate(22)"><path d="m11 1 2 8 8 4v2l-8-1v5l2 2v1l-4-1-4 1v-1l2-2v-5l-8 1v-2l8-4Z" fill="#f3f9ff"/></g>
<g fill="#c0dcff" opacity=".7"><path d="M114 83h12m-6-6v12m341 34h12m-6-6v12m12 166h12m-6-6v12" stroke="#c0dcff"/><circle cx="146" cy="119" r="2"/><circle cx="456" cy="68" r="2"/></g>
</svg>"""

# ---------------------------------------------------------------- pages
def board_html():
    rows = "".join(
        f'<tr><th scope="row"><a href="/forms/{f["slug"]}/" class="table-country"><span aria-hidden="true">{flag(f)}</span>{esc(f["country"])}</a></th>'
        f'<td>{esc(f["name"])}</td><td>{esc(REQ_LABEL[f["req"]])}</td><td>{esc(f["window_text"])}</td><td>{esc(cost_short(f))}</td></tr>'
        for f in FORMS)
    return (f'<div class="card table-card"><div class="table-scroll"><table class="data-table responsive">'
            f'<thead><tr><th scope="col">Country</th><th scope="col">Form</th><th scope="col">Status</th>'
            f'<th scope="col">Filing window</th><th scope="col">Official cost</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></div>'
            f'<p class="muted">Facts checked {CHECKED}. <a href="/forms/">All forms</a> · <a href="/compare/">Compare</a></p>')

def latest_changes_html():
    items = "".join(
        f'<article class="card change-item"><p class="change-date">{esc(d)}</p><h3>{esc(t)}</h3><p>{esc(b)}</p><p class="src">Source: {esc(src)}</p></article>'
        for d, t, b, src in CHANGES[:4])
    return f'<div class="change-list">{items}</div><div><a class="btn btn-secondary" href="/changes/">See every change {icon("arrow", 17)}</a></div>'

def how_it_works_html():
    steps = [("1 · Check", "Pick destination + landing date. We name the form and your exact filing window."),
             ("2 · Wait for the window", "Most forms open 1–7 days before arrival (Jamaica 30). Filing early is impossible — set the reminder."),
             ("3 · File officially — free", "File on the one government address. We never file forms or charge anything.")]
    cells = "".join(f'<div class="quick-item"><p class="quick-q">{esc(q)}</p><p class="muted">{esc(a)}</p></div>' for q, a in steps)
    return f'<div class="card quick-card"><div class="quick-grid how-grid">{cells}</div></div>'

def extra_tool_cards():
    extra = [("help", "Arrival Card vs Visa", "/arrival-card-vs-visa/", "Three documents, three clocks — which order to sort them."),
             ("list", "Compare Countries", "/compare-countries/", "Pick 2–3 countries. Exact facts side by side."),
             ("calendar", "Multi-Leg Planner", "/multi-leg-planner/", "Every stop, every window, in filing order.")]
    cards = "".join(
        f'<a href="{href}" class="card tool-card"><div class="tool-top"><span class="tool-icon">{icon(ic)}</span>{icon("arrow", 17)}</div>'
        f'<div><h3>{esc(t)}</h3><p>{esc(x)}</p></div></a>' for ic, t, href, x in extra)
    return f'<div class="tools-grid">{cards}</div>'

def page_home():
    title = "Arrival Card Checker: Do You Need One? Free Official Links"
    desc = f"Do you need an arrival card? Check {len(FORMS)} countries — Thailand TDAC, Malaysia MDAC, Singapore SG Arrival Card — exact filing window + official free site."
    steps = "".join(
        f'<li><span class="step-num">{i + 1}</span>{s}'
        + ('<span class="step-arrow" aria-hidden="true">→</span>' if i != 2 else "") + "</li>"
        for i, s in enumerate(["Pick country", "Pick landing date", "Get exact date"]))
    body = f"""{header("/")}
<main id="main" tabindex="-1">
<section class="hero">
  <div class="shell hero-in">
    {atlas_art()}
    <div class="hero-copy">
      <span class="hero-pill">{icon("compass", 15)} Digital arrival cards</span>
      <h1 class="hero-h1">Do you need an<br>arrival card?</h1>
      <ol class="hero-steps">{steps}</ol>
    </div>
  </div>
</section>
<div class="shell checker-wrap">
{checker_html(compact=True)}
{ad_native()}
<section class="section">
  <div class="section-head"><h2 class="section-title">Top Forms</h2>
  <a href="/forms/" class="view-all">View all forms {icon("arrow", 17)}</a></div>
  {country_cards(FORMS[:3])}
</section>
{ad_300("results")}
<section class="card official-box" aria-label="Scam alert">
<h2 class="section-title">Scam alert</h2>
<p class="muted">Thai Immigration measured at least 10% of arrivals registering through fraudulent TDAC sites in March 2026. Every form here is free on its official site (Aruba US$20 fee excepted) — test any website before you trust it.</p>
<div><a class="btn btn-secondary" href="/tools/scam-checker/">Use Scam Checker {icon("arrow", 17)}</a></div>
</section>
{section("Arrivals board — all " + str(len(FORMS)) + " forms", board_html())}
{section("Latest changes", latest_changes_html())}
{section("How it works", how_it_works_html())}
{section("Travel tools", tool_cards() + extra_tool_cards())}
<p class="muted">Checker privacy: it runs in your browser, asks for no passport details, and stores nothing until you tap Save trip.</p>
{section("Frequently asked questions", faq_rows([(q, esc(a)) for q, a in HOME_FAQ]))}
<section class="section" id="my-trips">
  <h2 class="section-title">My trips</h2>
  <p class="muted">Save a destination and landing date: My trips builds its filing checklist — form, official address, window-open day — with a printable <a href="/pack/">trip pack</a> and calendar file. Saved on this device only; clearing browser data deletes them.</p>
  <p class="muted" id="mt-empty">No saved trips yet — run the checker above and tap Save trip.</p>
  <div id="mt-list" class="timeline-list"></div>
</section>
{ad_end()}
<section class="card official-box">
<h2 class="section-title">Land with your arrival form already filed — free.</h2>
<p class="muted">Pick your destination and landing date. Confirm on the official site before you travel — rules change.</p>
<div><a class="btn btn-primary" href="#checker">Check your trip {icon("arrow", 17)}</a></div>
</section>
{sisters()}
{directory()}
</div>
</main>
{footer()}
"""
    extra = (website_schema() + faq_schema(HOME_FAQ) + web_schema(title, desc, "/")
             + itemlist_schema("Digital arrival cards", [(f["country"] + " — " + f["name"], "/forms/" + f["slug"] + "/") for f in FORMS])
             + forms_data_js()
             + f'<script src="/assets/js/search.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/checker.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/mytrips.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/trippack.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, "/", extra) + body

def search_block(placeholder="Search country or form"):
    return f"""<label class="field-label search-label">Find a country or form
<input type="search" id="site-search" placeholder="{esc(placeholder)}" class="field" autocomplete="off"></label>
<div id="search-results" class="suggestions-static"></div>"""

def page_forms_index():
    title = "Digital Arrival Cards by Country — Free Official List"
    desc = f"Every digital arrival form in one list: Thailand TDAC, Malaysia MDAC, Singapore SGAC, India e-Arrival, NZTD and {len(FORMS) - 5} more — status, window, official cost."
    cards = []
    for i, f in enumerate(FORMS):
        cards.append(country_card(f))
        if i == 8:
            cards.append(ad_native())
        if i == 14:
            cards.append(ad_300("results"))
    regions = []
    for f in FORMS:
        if f["region"] not in regions:
            regions.append(f["region"])
    chips = "".join(f'<button type="button" class="chip-btn" data-filter="region" data-value="{esc(r)}">{esc(r)}</button>' for r in regions)
    types = []
    for f in FORMS:
        if card_type(f)[0] not in types:
            types.append(card_type(f)[0])
    type_chips = "".join(f'<button type="button" class="chip-btn" data-filter="type" data-value="{esc(t)}">{esc(t)}</button>' for t in types)
    inner = f"""{search_block()}
<p class="muted">{len(FORMS)} verified forms · status, exact window and official cost on every card · facts checked {CHECKED}.</p>
<div class="chips filter-chips" role="group" aria-label="Filter by region"><button type="button" class="chip-btn is-selected" data-filter="region" data-value="">All regions</button>{chips}</div>
<div class="chips filter-chips" role="group" aria-label="Filter by type"><button type="button" class="chip-btn is-selected" data-filter="type" data-value="">All types</button>{type_chips}</div>
<div class="chips filter-chips" role="group" aria-label="Filter by cost"><button type="button" class="chip-btn is-selected" data-filter="cost" data-value="">Free + paid</button><button type="button" class="chip-btn" data-filter="cost" data-value="free">Free</button><button type="button" class="chip-btn" data-filter="cost" data-value="paid">Paid fee</button></div>
<p class="muted" id="forms-count" aria-live="polite"></p>
<div class="cards-3" id="forms-grid">{''.join(cards)}</div>
<section class="card official-box">
<h2 class="section-title">Can't find your country?</h2>
<p class="muted">Not in our checked list? That does not prove no form is needed. Brazil has no official digital arrival card portal that we found (checked 20 December 2026) — do not pay a site selling a Brazil arrival card. For any other country, check its official immigration site before you travel.</p>
<div><a class="btn btn-secondary" href="/official-links/">Official Links {icon("arrow", 17)}</a>
<a class="btn btn-secondary" href="/arrival-card-types/">Card Types</a></div>
</section>
{ad_end()}
<script>
(function(){{var q=document.getElementById('site-search'),grid=document.getElementById('forms-grid'),count=document.getElementById('forms-count'),state={{region:'',type:'',cost:''}};
function apply(){{var v=(q.value||'').toLowerCase().trim(),shown=0,active=!!(v||state.region||state.type||state.cost);
grid.querySelectorAll('.country-card').forEach(function(c){{var ok=(!v||c.getAttribute('data-search').indexOf(v)!==-1)&&(!state.region||c.getAttribute('data-region')===state.region)&&(!state.type||c.getAttribute('data-type')===state.type)&&(!state.cost||c.getAttribute('data-cost')===state.cost);c.style.display=ok?'':'none';if(ok)shown++;}});
grid.querySelectorAll('.ad-slot').forEach(function(a){{a.style.display=active?'none':'';}});
if(count)count.textContent=shown+' of '+grid.querySelectorAll('.country-card').length+' forms shown';}}
q.addEventListener('input',apply);
document.querySelectorAll('.filter-chips .chip-btn').forEach(function(ch){{ch.addEventListener('click',function(){{var g=ch.getAttribute('data-filter');document.querySelectorAll('.filter-chips .chip-btn[data-filter="'+g+'"]').forEach(function(x){{x.classList.remove('is-selected');}});ch.classList.add('is-selected');state[g]=ch.getAttribute('data-value');apply();}});}});apply();}})();
</script>"""
    body = header("/forms/") + panel("All forms", "Form directory", f"Search {len(FORMS)} verified arrival forms.", inner) + footer()
    extra = (itemlist_schema("Digital arrival cards by country", [(f["country"] + " — " + f["name"], "/forms/" + f["slug"] + "/") for f in FORMS])
             + web_schema(title, desc, "/forms/") + crumbs_schema([("Home", "/"), ("All Forms", "/forms/")])
             + forms_data_js() + f'<script src="/assets/js/search.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, "/forms/", extra) + body

def directory_table(forms, native_after=9):
    rows = []
    for i, f in enumerate(forms):
        rows.append(f"""<tr>
<th scope="row"><a href="/forms/{f["slug"]}/" class="table-country"><span aria-hidden="true">{flag(f)}</span>{esc(f["country"])} {icon("arrow", 14)}</a></th>
<td>{esc(f["name"])}</td>
<td>{esc(REQ_LABEL[f["req"]])}</td>
<td>{esc(f["window_text"])}</td>
<td>{esc(cost_short(f))}</td>
<td><a href="{esc(f["official"])}" target="_blank" rel="noopener" class="table-domain">{esc(f["official_label"])}{icon("external", 15)}</a></td>
</tr>""")
        if i + 1 == native_after:
            rows.append(f'<tr class="ad-row"><td colspan="6">{ad_native()}</td></tr>')
    return f"""<div class="card table-card"><div class="table-scroll">
<table class="data-table responsive">
<thead><tr><th scope="col">Country</th><th scope="col">Form</th><th scope="col">Status</th><th scope="col">Filing window</th><th scope="col">Official cost</th><th scope="col">Official domain</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div></div>"""

def page_which_countries():
    title = "Which Countries Require a Digital Arrival Card in 2026?"
    desc = f"The {len(FORMS)}-country master list: Thailand TDAC, Malaysia MDAC, Singapore SGAC and more — free official forms, filing windows, transit and scam warnings."
    mined = [
        ("Thailand, Malaysia or Singapore first?", 'All three open 3 days before arrival including the arrival/submission day. <a href="/forms/thailand-tdac/">TDAC</a> · <a href="/forms/malaysia-mdac/">MDAC</a> · <a href="/forms/singapore-sgac/">SGAC</a>'),
        ("Which window is longest?", 'Jamaica C5: up to 30 days before arrival. <a href="/forms/jamaica-c5/">Jamaica guide</a>'),
        ("Which is shortest?", 'New Zealand NZTD: within 24 hours before your trip starts. <a href="/forms/new-zealand-nztd/">NZTD guide</a>'),
        ("Any form with no fixed window?", 'Japan, China and Dominican Republic. <a href="/compare/">Compare all windows</a>'),
        ("Brazil?", 'No official digital arrival card portal found (checked 20 December 2026). Do not pay for one. <a href="/official-links/">Official links</a>'),
    ]
    inner = f"""<div class="card official-box"><h2 class="section-title">Answer in 10 seconds</h2>
<p class="muted">{len(FORMS)} countries in our verified set require (or strongly expect) a digital arrival form. Official forms are free — Aruba's portal collects a US$20 sustainability fee. Most windows open only days before travel, so filing too early fails.</p></div>
{directory_table(FORMS, native_after=10)}
<p class="muted">{len(FORMS)} verified forms · facts checked {CHECKED}. Confirm on the official site before you travel.</p>
{ad_300("results")}
{section("Quick answers", faq_rows(mined))}
{section("Frequently asked questions", faq_rows([(q, esc(a)) for q, a in WHICH_FAQ]))}
<div class="related-row"><a class="btn btn-secondary" href="/forms/">All Forms</a><a class="btn btn-secondary" href="/compare-countries/">Compare Countries</a><a class="btn btn-secondary" href="/forgot-arrival-card/">Forgot your card?</a></div>
{ad_end()}"""
    body = header("/which-countries-require-arrival-card/") + panel(
        "Which countries?", "Form directory", f"{len(FORMS)} verified arrival forms. Free official links.", inner) + footer()
    extra = (faq_schema(WHICH_FAQ) + web_schema(title, desc, "/which-countries-require-arrival-card/")
             + crumbs_schema([("Home", "/"), ("Which Countries Require an Arrival Card", "/which-countries-require-arrival-card/")])
             + itemlist_schema("Countries requiring a digital arrival card", [(f["country"] + " — " + f["name"], "/forms/" + f["slug"] + "/") for f in FORMS]))
    return head(title, desc, "/which-countries-require-arrival-card/", extra) + body

def page_compare():
    title = "Arrival Cards Compared: Windows, Costs, Official Sites"
    desc = "Every digital arrival form side by side: TDAC, MDAC, SG Arrival Card, All Indonesia, eTravel, India e-Arrival, NZTD — windows, costs, official sites."
    rows = []
    for i, f in enumerate(FORMS):
        rows.append(f"""<tr>
<th scope="row"><a href="/forms/{f["slug"]}/" class="table-country"><span aria-hidden="true">{flag(f)}</span>{esc(f["country"])}</a></th>
<td>{esc(f["name"])}</td><td>{esc(REQ_LABEL[f["req"]])}</td>
<td>{esc(f["window_text"])}</td><td>{esc(cost_short(f))}</td>
<td><a href="{esc(f["official"])}" target="_blank" rel="noopener" class="table-domain">{esc(f["official_label"])}{icon("external", 15)}</a></td></tr>""")
        if i + 1 == 10:
            rows.append(f'<tr class="ad-row"><td colspan="6">{ad_native()}</td></tr>')
    inner = f"""<div class="card table-card"><div class="table-scroll">
<table class="data-table responsive">
<thead><tr><th scope="col">Country</th><th scope="col">Form</th><th scope="col">Status</th><th scope="col">Filing window</th><th scope="col">Cost</th><th scope="col">Official domain</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div></div>
<p class="muted">Windows and costs checked {CHECKED} against official sources. Confirm on the official site before you travel.</p>
{section("The three rules that keep you safe", faq_rows([
    ("1 · The window is the product", "Most forms open only days before arrival — a site offering to file yours weeks ahead, guaranteed, cannot do what it promises."),
    ("2 · Free is the tell", "Every form here is free on its official site. Aruba's portal also collects a genuine US$20 sustainability fee — the only official charge in this table."),
    ("3 · None of them is a visa", 'An arrival form never replaces a visa or travel authorisation. <a href="/arrival-card-vs-visa/">Arrival card vs visa</a>'),
]))}
{ad_300("results")}
{section("Big destinations with no online arrival form", '<div class="card official-box"><p class="muted">The United States, United Kingdom and Schengen area run no traveller-filed arrival form — ESTA, UK ETA and EES are authorisations and border records, covered by <a href="https://eta-atlas.pages.dev" target="_blank" rel="noopener">ETA Atlas</a>. Australia still hands out a paper incoming passenger card. Brazil: no official digital arrival card portal found (checked 20 December 2026). If a site sells you an arrival form for these, close it.</p></div>')}
<div class="related-row"><a class="btn btn-secondary" href="/compare-countries/">Compare 2–3 Countries</a><a class="btn btn-secondary" href="/which-countries-require-arrival-card/">Which Countries</a>
<a class="btn btn-secondary" href="/tools/when-to-file/">When to File</a></div>
{ad_end()}"""
    body = header("/compare/") + panel("Compare arrival cards", "Form directory",
                                       "Windows, costs and official sites, side by side.", inner) + footer()
    extra = (itemlist_schema("Arrival cards compared", [(f["country"] + " — " + f["name"], "/forms/" + f["slug"] + "/") for f in FORMS])
             + web_schema(title, desc, "/compare/") + crumbs_schema([("Home", "/"), ("Compare", "/compare/")]))
    return head(title, desc, "/compare/", extra) + body

def page_official_links():
    title = "Arrival Card Official Sites by Country — Free, No Fee (2026)"
    desc = f"Official arrival card websites for {len(FORMS)} countries: Thailand TDAC, Malaysia MDAC, Singapore SG Arrival Card + {len(FORMS) - 3} more. Free government links — avoid fee sites."
    half = (len(FORMS) + 1) // 2
    boxes1 = "".join(official_box(f, with_country=True) for f in FORMS[:half])
    boxes2 = "".join(official_box(f, with_country=True) for f in FORMS[half:])
    inner = f"""{search_block()}
<p class="muted">One official government address per form, with its exact window · facts checked {CHECKED}. We are not the government and never ask for passport or payment.</p>
<div class="grid-2 official-grid">{boxes1}</div>
{ad_native()}
<div class="grid-2 official-grid">{boxes2}</div>
{ad_300("results")}
<section class="card official-box">
<h2 class="section-title">Brazil</h2>
<p class="muted">Brazil is not in our {len(FORMS)} arrival-card countries and we found no official Brazil digital arrival card portal (checked 20 December 2026). Do not pay a site selling a Brazil arrival card — check <a href="https://www.gov.br/mre/pt-br/assuntos/portal-consular/vistos/qgrv-simples-ing-07oct26.pdf" target="_blank" rel="noopener">Brazil's official visa table (gov.br, updated 7 October 2026)</a>.</p>
</section>
{section("Five signs you are on a copycat site", faq_rows([
    ("1 · It asks you to pay for the form", "Every arrival form is free on its official site. Aruba's US$20 fee is charged inside the official TRIP Aruba portal only."),
    ("2 · The address is almost right", "Look-alike domains add words like online, apply or official around the real name. Match the complete hostname."),
    ("3 · It promises to file weeks early", "Most windows open 1–7 days before arrival (Jamaica 30). Early filing is rejected, not queued."),
    ("4 · It sells urgency", "Countdown timers and express processing do not exist on the real systems."),
    ("5 · It came from an ad", "Type the official address yourself, or start from this page."),
]) + f'<div><a href="/tools/scam-checker/" class="btn btn-secondary">Use Scam Checker {icon("arrow", 17)}</a></div>')}
<div class="related-row"><a class="btn btn-secondary" href="/forms/">All Forms</a><a class="btn btn-secondary" href="/which-countries-require-arrival-card/">Which Countries</a><a class="btn btn-secondary" href="/forgot-arrival-card/">Forgot your card?</a></div>
{ad_end()}
<script>
(function(){{var q=document.getElementById('site-search');q.addEventListener('input',function(){{var v=q.value.toLowerCase();
document.querySelectorAll('.official-grid .official-box').forEach(function(b){{b.style.display=(!v||b.textContent.toLowerCase().indexOf(v)!==-1)?'':'none';}});}});}})();
</script>"""
    body = header("/official-links/") + panel(
        "Official links", "Form directory", "Use the government domain shown for each form.", inner) + footer()
    extra = (web_schema(title, desc, "/official-links/")
             + itemlist_schema("Arrival card guides with official sites", [(f["country"] + " — " + f["name"], "/forms/" + f["slug"] + "/") for f in FORMS])
             + crumbs_schema([("Home", "/"), ("Official links", "/official-links/")])
             + forms_data_js() + f'<script src="/assets/js/search.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, "/official-links/", extra) + body

def quick_answer(f):
    who = REQ_LABEL[f["req"]] + (" · Citizens file too" if f["citizen"] == "files" else " · Citizens exempt")
    items = [("Free?", "Yes · Free" if f["cost"] == "Free" else "Form free · US$20 fee"),
             ("When?", window_short(f)),
             ("Who?", who),
             ("Official site?", "Government portal")]
    cells = "".join(
        f'<div class="quick-item"><p class="quick-q">{esc(q)}</p><strong class="quick-a">{esc(a)}</strong></div>'
        for q, a in items)
    return f"""<section aria-label="Quick answer — {esc(f["name"])}" class="card quick-card">
<p class="quick-title">Quick answer — {esc(f["name"])}</p>
<div class="quick-grid">{cells}</div>
<p class="muted">{esc(f["window_text"])}. Official cost: {esc(f["cost"])}.</p>
</section>"""

def weekday_table(f):
    wd = f.get("open_days", f["window_days"])
    if wd is None:
        return f"""<section class="section"><h2 class="section-title">Filing days</h2>
<div class="card official-box"><p>There is no fixed filing window to count back from: {esc(f["window_text"].lower())}. File once your flights are confirmed.</p></div></section>"""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    rows = "".join(
        f"<tr><td>{d}</td><td>{days[(i - wd) % 7]}</td><td>{d} (arrival day)</td></tr>"
        for i, d in enumerate(days))
    return f"""<section class="section"><h2 class="section-title">Filing days</h2>
<div class="card table-card"><div class="table-scroll">
<table class="data-table"><thead><tr><th scope="col">You land on</th><th scope="col">Earliest you can file</th><th scope="col">Latest</th></tr></thead>
<tbody>{rows}</tbody></table></div></div>
<p class="muted">How to read this: find your landing weekday, file on or after the middle column, and no later than arrival day. Count back from the day you land in {esc(f["country"])}, not the day you leave home. Exact dates: <a href="/tools/when-to-file/?form={f["slug"]}">when-to-file calculator</a> · <a href="/deadline-countdown/">deadline countdown</a>.</p></section>"""

def ics_block(f):
    if f.get("open_days", f["window_days"]) is None:
        return f"""<div class="card checker-card guide-checker">
<p class="muted">No fixed filing window. {esc(f["window_text"])}. File once your flights are confirmed.</p>
<div class="verdict-actions">{official_button(f)}
<button type="button" class="btn btn-secondary fp-copy">Copy reminder</button></div>
<p class="muted fp-copy-msg" aria-live="polite"></p>
</div>"""
    return f"""<div class="card checker-card fp-ics guide-checker" data-form-slug="{f["slug"]}">
<form class="checker-form" onsubmit="return false">
  <label class="field-label">Form<input class="field" type="text" readonly value="{esc(f["country"])} · {esc(f["name"])}"></label>
  <label class="field-label">Landing date<input type="date" lang="en-GB" class="field fp-ics-date" autocomplete="off" required></label>
  <button type="button" class="btn btn-primary check-btn fp-ics-btn">{icon("calendar", 18)} Add calendar reminder</button>
</form>
<p class="fp-ics-preview verdict-text" aria-live="polite"></p>
<p class="muted">Rule: {esc(f["window_text"])}. The .ics file covers the day your window opens through arrival day — open it to add the reminder. Generated in your browser; nothing is sent anywhere.</p>
<div class="verdict-actions">
<button type="button" class="btn btn-secondary fp-copy">Copy reminder</button>
<span class="muted fp-ics-msg" aria-live="polite"></span>
<span class="muted fp-copy-msg" aria-live="polite"></span></div>
</div>"""

def exemption_line(f):
    import re as _re
    sents = []
    for t in [f["who"]] + list(f["notes"]) + [a for q, a in f["faq"]]:
        sents += _re.split(r"(?<=[.!?])\s+", t)
    hits = []
    for sent in sents:
        low = sent.lower()
        if "visa-exemption" in low or "visa exemption" in low:
            continue
        if _re.search(r"exempt|residents? (use|entering|travelling)|do not file|not required|without clearing|without passing|airside|k-eta|under 8|alien resident|permanent resident|diplomat", low):
            clean = sent.strip()
            if clean and clean not in hits and clean != f["who"].strip():
                hits.append(clean)
    citizen = (f"Citizens of {f['country']} file this too." if f["citizen"] == "files"
               else f"Citizens of {f['country']} do not file this form.")
    if hits:
        return citizen + " " + " ".join(hits[:2])
    return citizen + " No other exemption is stated in our verified guide — check the official site before you travel."

def facts_table(f):
    rows = [("Status", f["status"]), ("Filing window", f["window_text"]),
            ("Official cost", f["cost"]), ("Since", f["since"]),
            ("Run by", f["operator"]), ("Region", f["region"])]
    body = "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in rows)
    return (f'<div class="card table-card"><div class="table-scroll"><table class="data-table responsive">'
            f'<tbody>{body}</tbody></table></div></div>')

def page_form(f):
    title_name = f["name"] if f["name"].lower().startswith(f["country"].lower()) else f'{f["country"]} {f["name"]}'
    SHORT = {"barbados-travel-form": "Barbados Travel Form", "dominican-republic-eticket": "Dominican Republic e-Ticket",
             "aruba-ed-card": "Aruba TRIP (ED Card)", "indonesia-all-indonesia": "Indonesia All Indonesia Card",
             "south-korea-e-arrival": "South Korea e-Arrival Card", "japan-visit-japan-web": "Visit Japan Web"}
    title_name = SHORT.get(f["slug"], title_name)
    free_word = " Free" if f["cost"] == "Free" else ""
    title = f'{title_name}: How to Fill{free_word}, When & Official Site'
    if len(title) > 62: title = f'{title_name}: When, Cost & Official Site'
    if len(title) > 62: title = f'{title_name} — Official Site & Window'
    window_short_text = f["window_text"].split(",")[0].split(" — ")[0].lower()
    desc = (f'How to fill the {title_name}{free_word.lower()}: who must file, when to file '
            f'({window_short_text}), official cost and the one official site.')
    if len(desc) > 165:
        desc = (f'{title_name}: who must file, when the window opens, official cost ({cost_short(f).lower()}) '
                f'and the one official site — {f["official_label"]}.')
    if len(desc) < 110:
        desc = desc + " Free checker, exact dates, no account."
    steps = "".join(
        f'<li class="step-row"><span class="step-badge">{i + 1}</span><span>{esc(x)}</span></li>'
        for i, x in enumerate(f["steps"]))
    def watch_title(x):
        t = x.split(". ")[0].split(" — ")[0].split(": ")[0].strip().rstrip(".")
        return t if len(t) <= 72 else t[:69].rsplit(" ", 1)[0] + "…"
    watch = [(watch_title(x), esc(x)) for x in f["notes"]]
    related = [o for o in FORMS if o["region"] == f["region"] and o["slug"] != f["slug"]]
    badges = (cost_badge(f) + " " + badge(icon("shield", 15) + " Official link verified", "official")
              + " " + badge(esc(window_short(f)), "neutral")
              + " " + badge(esc(REQ_LABEL[f["req"]]), "neutral")
              + " " + badge(esc(card_type(f)[0]), "neutral")
              + " " + badge(esc(f["region"]), "neutral"))
    japan_note = ""
    if f["slug"] == "japan-visit-japan-web":
        japan_note = '<p class="muted">Official information: services.digital.go.jp/en/visit-japan-web/</p>'
    inner = f"""<nav class="chips guide-tabs no-print" aria-label="Guide sections">
<a class="chip-btn" href="#quick-answer">Quick answer</a><a class="chip-btn" href="#dates">Dates</a>
<a class="chip-btn" href="#steps">Steps</a><a class="chip-btn" href="#mistakes">Mistakes</a>
<a class="chip-btn" href="#guide-faq">FAQ</a>
<button type="button" class="chip-btn" onclick="window.print()">{icon("print", 16)} Print one page</button></nav>
<div class="badges-row">{badges}</div>
<div class="grid-2" id="quick-answer">{quick_answer(f)}{official_box(f)}</div>
{section("Facts", facts_table(f))}
{japan_note}
{card_type_card(f)}
{ad_native()}
{section("Check your exact dates", ics_block(f), sid="dates")}
{section("What you need", f'<div class="card official-box need-box"><p>{esc(f["need"])}</p><p class="muted">Status: {esc(f["status"])} · Since: {esc(f["since"])} · Run by: {esc(f["operator"])}</p></div>')}
{section("Who files — and who is exempt", faq_rows([
    ("Visitors", esc(f["who"])),
    ("Citizens of " + f["country"], "Citizens file this too." if f["citizen"] == "files" else "Citizens do not file this form."),
    ("Residents & exempt categories", esc(exemption_line(f))),
]))}
{section("How to file", f'<ol class="card steps-card">{steps}</ol>', sid="steps")}
{ad_300("results")}
{weekday_table(f)}
{section("Watch out", faq_rows(watch), sid="mistakes")}
{section("Family, transit & fixing mistakes", faq_rows([
    ("Family and group travel", esc(FAMILY_NOTE.get(f["slug"], FAMILY_DEFAULT)) + ' <a href="/family-group-filing/">Count your forms</a>'),
    ("Connecting or transiting?", esc(TRANSIT_NOTE.get(f["slug"], TRANSIT_DEFAULT)) + ' <a href="/transit-layover/">Transit checker</a>'),
    ("Made a mistake? Edit or re-file", esc(EDIT_NOTE.get(f["slug"], EDIT_DEFAULT))),
    ("Common mistakes", 'Use your landing date, not your departure date. Check the full hostname before filing. <a href="/common-mistakes/">All common mistakes</a>'),
    ("Do I file on Arrival Atlas?", "No. File on the official government site."),
]))}
{section("Questions", faq_rows([(q, esc(a)) for q, a in f["faq"]]), sid="guide-faq")}
<p class="src">Source: {esc(f["source"])}. Checked on {esc(f.get("checked", CHECKED))}. General information only, not immigration advice — confirm on the official site before you travel.</p>
<section class="section"><h2 class="section-title">Next steps</h2>
<div class="related-row">
<a href="/tools/when-to-file/?form={f["slug"]}" class="btn btn-secondary">Your exact filing dates</a>
<a href="/tools/scam-checker/" class="btn btn-secondary">Scam Checker</a>
<a href="/tools/checklist/" class="btn btn-secondary">Multi-country checklist</a>
<a href="/document-checklist/" class="btn btn-secondary">Document checklist</a>
<a href="/arrival-card-vs-visa/" class="btn btn-secondary">Arrival card vs visa</a>
<a href="/official-links/" class="btn btn-secondary">Official Links</a>
</div></section>
{section("More forms in " + f["region"], country_cards(related))}
{ad_end()}
<div class="sticky-official no-print"><strong class="sticky-label">{esc(f["name"])} · Official government portal</strong>{official_button(f)}</div>
<div class="sticky-spacer" aria-hidden="true"></div>
<script>
(function(){{var b=document.querySelector('.fp-copy');if(!b)return;b.addEventListener('click',function(){{
var p=document.querySelector('.verdict-text');var t='{esc(f["country"])} — {esc(f["name"])}: '+(p?p.textContent+' ':'')+'Rule: {esc(f["window_text"])}. Official site: {esc(f["official"])}';
if(navigator.clipboard)navigator.clipboard.writeText(t);var m=document.querySelector('.fp-copy-msg');if(m)m.textContent='Reminder copied.';}});}})();
</script>"""
    crumb = f'<a href="/forms/">All forms</a> / {esc(f["name"])}'
    body = header("/forms/") + panel(
        f["full"], f'{flag(f)} {f["country"]} · {f["name"]} · {f["region"]}',
        f["status_line"], inner, crumb=crumb) + footer()
    extra = (howto_schema(f) + faq_schema(f["faq"]) + web_schema(title, desc, f'/forms/{f["slug"]}/')
             + crumbs_schema([("Home", "/"), ("All Forms", "/forms/"), (f["name"], f'/forms/{f["slug"]}/')]))
    if f.get("open_days", f["window_days"]) is not None:
        extra += (forms_data_js() + f'<script src="/assets/js/mytrips.js?v={ASSET_V}" defer></script>\n'
                  + f'<script src="/assets/js/trippack.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, f'/forms/{f["slug"]}/', extra) + body
TOOL_FAQ_SCAM = [
 ("How does the scam-site checker work?", "Paste the address of the site you are looking at. We compare its domain with the official arrival-form addresses published on this site. An exact match (or a page on the official domain) passes. Anything else is flagged with the specific warning signs we found — form-name words in the domain, 'official' or 'apply' padding, or a non-government address. The check runs entirely in your browser; the address you paste is never sent anywhere."),
 ("A site says it is 'official' but your checker flags it. Who is right?", "Arrival forms live on exactly one government address each — they are listed on our official links page. A commercial site can be a legitimate paid agent, but it is never the government, and the form itself is always free on the official address. If a site charges for the form, you do not need it."),
 ("I already paid a copycat site. What now?", "File again on the official site inside your window — a copycat submission may never reach the immigration system. Then contact your card issuer about the charge, and change any password you reused on that site."),
 ("What should an arrival form cost?", "Nothing. Every official arrival form on this site is free. The single exception is Aruba: its form is free, but the official portal also collects a real US$20 sustainability fee from most air arrivals. Any other charge, for any form, is a third party's markup."),
]
TOOL_FAQ_LIST = [
 ("How does the trip checklist builder work?", "Add each country you will arrive in, with its arrival date. The builder works out each form's personal filing window — the day it opens and the day it closes — sorts your forms into the order the windows open, and prints as a clean checklist. It runs entirely in your browser: nothing is stored or sent anywhere, and it never asks for passport details."),
 ("Can one trip really need several arrival forms?", "Yes. Each country runs its own form on its own clock. A Thailand → Malaysia → Singapore → Indonesia loop needs four forms, and because each window is tied to that country's arrival date, they open one by one as you travel — which is exactly what the schedule shows."),
 ("What do I do with the printed checklist?", "Tick each form off as you file it inside its window, and keep the printout with your travel documents. Each row carries the one official address to file on, so you never have to search for it — searching is how travellers land on copycat sites."),
]

WHEN_FAQ = [
 ("How many days before arrival can I submit an arrival card?",
  f"It depends on the country, and the window is short: most of the {len(FORMS)} forms on this site open 1 to 7 days before you land (Jamaica opens 30 days ahead), and three (Japan, China, Dominican Republic) have no fixed window. Filing earlier than the window is not possible — the official form will not accept your arrival date yet. Pick your form and landing date above and the calculator gives your exact first filing day."),
 ("Do I count back from the day I leave home or the day I land?",
  "The day you land in the destination. On an overnight flight you land the day after you leave, and counting from departure makes you file a day too early. Every date this calculator gives is counted back from your arrival date in the destination."),
 ("What if my window is already open?",
  "File now, on the official site linked in your result. Most windows stay open until arrival day, but leaving it to the airport means queues, kiosks and copycat sites found in a panic search. The official form is free (Aruba's US$20 sustainability fee is the one stated exception)."),
 ("Can I file weeks ahead to be safe?",
  "For most arrival cards, no — and anyone selling 'file weeks ahead, guaranteed' cannot do what they promise, because the official system itself will not take the submission yet. What you can do weeks ahead is set the reminder: download the calendar file above for the morning your window opens."),
]

VS_FAQ = [
 ("Is the TDAC (or MDAC, or SG Arrival Card) a visa?",
  "No. An arrival card is a short declaration filed days before you land — who you are, where you are staying, how you arrive. It does not grant permission to enter and does not decide how long you may stay. If your passport needs a visa for the destination, you still need that visa, applied for separately and usually much earlier."),
 ("What is the difference between an arrival card and an ETA?",
  "An electronic travel authorisation (ETA, ESTA, ETIAS and their cousins) is a pre-travel permission linked to your passport, usually applied for weeks or months ahead and valid for repeated trips. An arrival card is filed for one arrival, inside a window of a few days. Some trips need both, one of them, or neither — they are checked by different systems."),
 ("Which do I sort out first: visa, ETA or arrival card?",
  "In clock order. Visa first (it can take weeks), then any travel authorisation, and the arrival card last — most windows only open 1 to 7 days before landing, so it cannot be done early even if you want to. Set a reminder for the day its window opens instead."),
 ("If my arrival card is approved, can I definitely enter?",
  "An arrival-card confirmation is not an entry guarantee. The border officer still decides admission, and your passport, visa or authorisation must be in order on its own. What the filed card does is satisfy the declaration the country requires before you arrive — skipping it means queues and delays at the border."),
]

FORGOT_TIER = {
 "south-korea-e-arrival": ("paper", "Paper card still accepted — lowest stakes on this site. Filing online ahead only speeds up the gate."),
 "japan-visit-japan-web": ("paper", "Optional and recommended; paper cards still exist, so forgetting is an inconvenience, not a crisis."),
 "china-arrival-card": ("paper", "Online filling is optional — paper cards and on-site devices remain at the port."),
 "new-zealand-nztd": ("paper", "Digital or paper: the NZTD can still be completed on paper if you missed the 24-hour digital window."),
 "thailand-tdac": ("airport", "Paper TM6 abolished, but airport kiosks are the official backup if you cannot file online — filing ahead is faster, and some airlines ask at check-in."),
 "cambodia-e-arrival": ("airport", "Tablets are available at the airport if you could not file in advance — filing ahead is the fast lane."),
 "barbados-travel-form": ("airport", "Kiosks on arrival are the stated backup — still, file inside the 72-hour window if you can."),
 "taiwan-twac": ("airport", "Online-only since October 2025: arriving without it means completing it at the airport, slower. Official advice is to file before departure."),
 "india-e-arrival": ("none-stated", "No paper fallback: paper disembarkation cards were permanently discontinued on 1 April 2026. File online inside the 72-hour window before you travel."),
 "cuba-dviajeros": ("none-stated", "The QR code is checked before boarding by many airlines — file before you get to the airport."),
 "curacao-di-card": ("none-stated", "Fill it in before the airport: airline staff may ask for the confirmation."),
 "vietnam-pai": ("none-stated", "Pilot rolling out airport by airport — begun as an encouragement, not yet a nationwide mandate. Check your arrival airport's rule."),
 "jamaica-c5": ("none-stated", "Paper card replaced in September 2023. File free at enterjamaica.gov.jm up to 30 days before arrival; if you forgot, file immediately before check-in and save the confirmation."),
 "papua-new-guinea-pngdac": ("airport", "Self-service kiosks at Jacksons International Airport run the same PNGDAC — filing ahead on pngdac.ica.gov.pg is faster."),
}
FORGOT_DEFAULT = ("none-stated", "Our verified guide records no paper or kiosk fallback for this form — treat filing inside the window, before check-in, as required. Airlines may ask for the confirmation at check-in.")

# Jamaica C5 became a full guide on 23 Dec 2026; no pre-guide extras remain.
FORGOT_EXTRA = []

FORGOT_FAQ = [
 ("What happens if I don't fill in the arrival card?",
  "It depends on the country. Where paper or airport kiosks remain (South Korea, Japan, China, New Zealand, Thailand, Cambodia, Barbados) you complete it on arrival and lose time. Where paper was abolished with no stated fallback (India, Cuba and others) you may be stopped at check-in or held at immigration until it is filed. There is no advantage in skipping it — the official forms are free and take minutes inside the window."),
 ("I forgot my arrival card and my flight is today. What do I do?",
  "File it now on the official government site if your window is open — most windows include the arrival day itself, so same-day filing is normally still accepted. Use only the official address from our official links page; a site charging you is a look-alike. Save the confirmation or QR code on your phone before check-in."),
 ("Do transit passengers need an arrival card?",
  "Usually not if you stay in the international transit area and never pass immigration. The moment you clear immigration — to collect bags, change airports, self-transfer or sleep in a hotel — you are an arrival and the form applies. Exemptions are country-specific, so check your destination guide's transit note."),
 ("I made a mistake on my arrival card. Can I fix it?",
  "Check the official site for an update option first — Thailand's TDAC, for example, lets you update most details, and where a field cannot be changed you submit a fresh form so the latest valid submission is used. If the official site offers no update path, file a new correct form if it accepts one, and tell the immigration officer on arrival."),
 ("Can I fill the arrival card earlier than 3 days before?",
  "Usually no. Most forms only accept filings inside a short window (commonly 3 days including the arrival day; New Zealand only 24 hours; Taiwan and Cambodia 7 days). Filing early is rejected, not queued — use the when-to-file calculator for your exact first filing day."),
]

WHICH_FAQ = [
 ("Which countries require a digital arrival card in 2026?",
  f"{len(FORMS)} in our verified set, including Thailand (TDAC), Malaysia (MDAC), Singapore (SGAC), Indonesia, Philippines, Cambodia, Taiwan, South Korea, Japan, China, India, Vietnam, Maldives, Laos, New Zealand, Papua New Guinea, Cuba, Dominican Republic, Aruba, Curaçao, Barbados and Jamaica."),
 ("Is the digital arrival card free?",
  "Yes, official arrival cards are free (Aruba's form is free but its portal collects a US$20 sustainability fee). Sites charging a processing fee are look-alikes; use official government links."),
 ("How early can I submit the TDAC or MDAC?",
  "Within a short pre-arrival window, commonly 3 days before arrival including the arrival day. Each country guide states its exact window, and the when-to-file checker calculates yours."),
 ("Do transit passengers need an arrival card?",
  "Usually not if staying airside without passing immigration, but exemptions vary by country — check your destination guide's transit note, or the forgot/transit verdict picker."),
 ("What happens if I don't fill the arrival card?",
  "Delay at check-in or the border, possibly being sent to complete it at the airport or refused boarding where airlines check. It takes minutes inside the window — see the forgot-your-arrival-card page for the fallback by country."),
]


# ---------------------------------------------------------------- feature pages (23 Dec 2026)
def _options(selected="thailand-tdac"):
    return "".join(
        f'<option value="{f["slug"]}"{" selected" if f["slug"] == selected else ""}>{esc(f["country"])} — {esc(f["name"])}</option>'
        for f in FORMS)

def page_card_types():
    title = "Arrival Card Types: Digital, Paper, ED, e-Ticket Explained"
    desc = f"Digital arrival card vs paper card vs ED card vs e-Ticket vs ETA: what each type covers — immigration, customs, health — for all {len(FORMS)} verified forms."
    types = [
        ("Digital arrival card", "Online replacement for the paper landing card. Immigration declaration, filed days before you land. Example: Thailand TDAC."),
        ("Paper card", "Handed out on the plane or at the border. Still accepted in South Korea, Japan and China — abolished in Thailand, India, Taiwan and Jamaica."),
        ("e-Arrival / ED card", "Same job, local name: e-Arrival (India, Cambodia), ED / DI card (Curaçao, Aruba's old card). Embarkation/disembarkation declaration."),
        ("Declaration bundle", "One filing covering immigration + customs + health. Example: Indonesia All Indonesia, Philippines eTravel, Cuba D'Viajeros."),
        ("e-Ticket (entry + exit)", "One form filed twice: before you enter and again before you leave. Example: Dominican Republic e-Ticket, Laos LDIF."),
        ("ETA / eVisa — not a card", "Permission to travel or enter, arranged first, often paid. An arrival card never replaces a visa or ETA."),
    ]
    cards = "".join(
        f'<div class="card tool-card"><div class="tool-top"><span class="tool-icon">{icon("list")}</span></div>'
        f'<div><h2>{esc(t)}</h2><p>{esc(x)}</p></div></div>' for t, x in types)
    rows = []
    for i, f in enumerate(FORMS):
        t, covers, direction = card_type(f)
        rows.append(f"""<tr>
<th scope="row"><a href="/forms/{f["slug"]}/" class="table-country"><span aria-hidden="true">{flag(f)}</span>{esc(f["country"])} {icon("arrow", 14)}</a></th>
<td>{esc(f["name"])}</td><td>{esc(t)}</td><td>{esc(" · ".join(covers))}</td><td>{esc(direction)}</td></tr>""")
        if i + 1 == 11:
            rows.append(f'<tr class="ad-row"><td colspan="5">{ad_native()}</td></tr>')
    faq = [("Is an ED card the same as an arrival card?", "Yes. ED (embarkation/disembarkation) card, DI card, landing card and arrival card are local names for the same declaration."),
           ("Is an arrival card an ETA or eVisa?", "No. An ETA or visa is permission to travel or enter, arranged first. The arrival card is a declaration filed close to the trip. Many trips need both."),
           ("Which forms also cover customs or health?", "See the Covers column above: declaration bundles (Indonesia, Philippines, Cuba) and immigration-plus-customs forms (Japan, Barbados, Jamaica) cover more than immigration alone.")]
    inner = f"""<div class="tools-grid type-grid">{cards}</div>
{section("Every form by type", f'''<div class="card table-card"><div class="table-scroll">
<table class="data-table responsive">
<thead><tr><th scope="col">Country</th><th scope="col">Form</th><th scope="col">Type</th><th scope="col">Covers</th><th scope="col">Direction</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div></div>''')}
{ad_300("results")}
{section("Questions", faq_rows([(q, esc(a)) for q, a in faq]))}
<div class="related-row"><a class="btn btn-primary" href="/forms/">All Forms {icon("arrow", 17)}</a>
<a class="btn btn-secondary" href="/arrival-card-vs-visa/">Arrival Card vs Visa</a>
<a class="btn btn-secondary" href="/departure-and-customs-forms/">Departure &amp; Customs Forms</a></div>
{ad_end()}"""
    body = header("/forms/") + panel("Arrival card types", "Card types",
                                     "Digital, paper, ED, e-Ticket — and what each one covers.", inner) + footer()
    extra = (faq_schema(faq) + web_schema(title, desc, "/arrival-card-types/")
             + crumbs_schema([("Home", "/"), ("Arrival Card Types", "/arrival-card-types/")])
             + itemlist_schema("Arrival card types by country", [(f["country"] + " — " + card_type(f)[0], "/forms/" + f["slug"] + "/") for f in FORMS]))
    return head(title, desc, "/arrival-card-types/", extra) + body

def page_transit():
    title = "Transit & Layover: Do You Need an Arrival Card?"
    desc = "Changing planes? Airside transit, entering the country, or self-transfer — pick country + transit type for the arrival-card verdict and official link."
    faq = [("Do transit passengers need an arrival card?", "Usually not if you stay airside without passing immigration. Clearing immigration — bags, hotel, self-transfer — makes you an arrival, and the form applies. Exemptions vary by country."),
           ("What is a self-transfer?", "Separate tickets where you collect bags and check in again. You pass immigration, so you file the arrival card like any arrival."),
           ("Where is the transit rule confirmed?", "On the official government site for your form — the verdict above links straight to it.")]
    inner = f"""<div class="card checker-card">
<form class="checker-form checker-form-2" onsubmit="return false">
<label class="field-label">Transit country<select id="tr-country" class="field">{_options()}</select></label>
<label class="field-label">Your transit<select id="tr-type" class="field">
<option value="airside">Airside only — no immigration</option>
<option value="enter">Entering the country (hotel / leaving airport)</option>
<option value="self">Self-transfer — collect bags, check in again</option>
</select></label>
<button class="btn btn-primary check-btn" type="button" id="tr-go">Check {icon("arrow", 19)}</button>
</form>
<div id="tr-result" aria-live="polite"></div>
</div>
{ad_native()}
{section("The rule in one line", faq_rows([
    ("Airside", "No immigration = usually no arrival card."),
    ("Entering or self-transfer", "You pass immigration = you are an arrival. File the card inside its window."),
]))}
{ad_300("results")}
{section("Questions", faq_rows([(q, esc(a)) for q, a in faq]))}
<div class="related-row"><a class="btn btn-secondary" href="/forgot-arrival-card/">Forgot Arrival Card</a>
<a class="btn btn-secondary" href="/tools/when-to-file/">When to File</a></div>
{ad_end()}
<script>
(function(){{var c=document.getElementById('tr-country'),t=document.getElementById('tr-type'),r=document.getElementById('tr-result');
function esc(s){{return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');}}
function verdict(){{var f=null;window.FORMS.forEach(function(x){{if(x.slug===c.value)f=x;}});if(!f)return;
var title,text,badge;
if(t.value==='airside'){{badge='Usually no card';title='No '+f.name+' for airside transit';text=f.transit;}}
else{{badge='File the card';title='You are an arrival in '+f.country;text='You pass immigration, so the '+f.name+' applies. Window: '+f.window_text+'. Official cost: '+f.cost+'. '+f.transit;}}
r.innerHTML='<div class="verdict verdict-open"><span class="badge badge-neutral">'+esc(badge)+'</span><strong class="verdict-title">'+esc(title)+'</strong><p class="verdict-text">'+esc(text)+'</p><div class="verdict-actions"><a class="btn btn-primary" href="'+f.official+'" target="_blank" rel="noopener">Go to Official Site</a><a class="btn btn-secondary" href="/forms/'+f.slug+'/">Read guide</a></div></div>';}}
c.addEventListener('change',verdict);t.addEventListener('change',verdict);
document.getElementById('tr-go').addEventListener('click',verdict);verdict();}})();
</script>"""
    body = header("/tools/") + panel("Transit & layover", "Travel tools",
                                     "Airside, entering, or self-transfer — do you file?", inner) + footer()
    extra = (webapp_schema("Transit Arrival Card Checker", desc, "/transit-layover/")
             + faq_schema(faq) + web_schema(title, desc, "/transit-layover/")
             + crumbs_schema([("Home", "/"), ("Transit & Layover", "/transit-layover/")])
             + forms_data_js())
    return head(title, desc, "/transit-layover/", extra) + body

def page_family():
    title = "Family & Group Arrival Card Filing: How Many Forms?"
    desc = "Filing arrival cards for a family or group? Pick the country and travellers, children included — see how many forms you need and who files for children."
    faq = [("Can I file one arrival card for my whole family?", "Mostly no: the default is one filing per traveller, children included. The Dominican Republic e-Ticket and Papua New Guinea PNGDAC let one application cover a group; Japan lets children be added to a parent's account, each with their own QR code."),
           ("Do babies and children need arrival cards?", "Yes where the form is per traveller — New Zealand and Aruba say so explicitly, infants included. A caregiver files for the child."),
           ("Does Arrival Atlas collect family details?", "No. This counter runs in your browser and asks only for numbers — never names or passport details.")]
    inner = f"""<div class="card checker-card">
<form class="checker-form checker-form-2 fam-form" onsubmit="return false">
<label class="field-label">Country<select id="fam-country" class="field">{_options()}</select></label>
<label class="field-label">Adults<input id="fam-adults" type="number" min="1" max="30" value="2" class="field"></label>
<label class="field-label">Children (incl. babies)<input id="fam-children" type="number" min="0" max="30" value="1" class="field"></label>
<button class="btn btn-primary check-btn" type="button" id="fam-go">Count forms {icon("arrow", 19)}</button>
</form>
<div id="fam-result" aria-live="polite"></div>
</div>
{ad_native()}
{section("Group options in our checked list", faq_rows([
    ("Dominican Republic e-Ticket", "One application can include the people travelling with you."),
    ("Papua New Guinea PNGDAC", "Submit for one person or for a group on the official site."),
    ("Japan Visit Japan Web", "Children addable to a parent's account — each traveller still gets their own QR code."),
    ("Everywhere else", "One filing per traveller is the default. Check the official site for a group option."),
]))}
{ad_300("results")}
{section("Questions", faq_rows([(q, esc(a)) for q, a in faq]))}
{ad_end()}
<script>
(function(){{var c=document.getElementById('fam-country'),a=document.getElementById('fam-adults'),k=document.getElementById('fam-children'),r=document.getElementById('fam-result');
function esc(s){{return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');}}
function verdict(){{var f=null;window.FORMS.forEach(function(x){{if(x.slug===c.value)f=x;}});if(!f)return;
var adults=Math.max(1,parseInt(a.value,10)||1),kids=Math.max(0,parseInt(k.value,10)||0),total=adults+kids;
r.innerHTML='<div class="verdict verdict-open"><span class="badge badge-neutral">'+esc(f.country)+' · '+esc(f.name)+'</span><strong class="verdict-title">'+total+' traveller'+(total===1?'':'s')+' = plan for '+total+' filing'+(total===1?'':'s')+'</strong><p class="verdict-text">'+esc(f.family)+' Window: '+esc(f.window_text)+'. Official cost: '+esc(f.cost)+'.</p><div class="verdict-actions"><a class="btn btn-primary" href="'+f.official+'" target="_blank" rel="noopener">Go to Official Site</a><a class="btn btn-secondary" href="/forms/'+f.slug+'/">Read guide</a></div></div>';}}
[c,a,k].forEach(function(el){{el.addEventListener('change',verdict);el.addEventListener('input',verdict);}});
document.getElementById('fam-go').addEventListener('click',verdict);verdict();}})();
</script>"""
    body = header("/tools/") + panel("Family & group filing", "Travel tools",
                                     "How many forms — children included.", inner) + footer()
    extra = (webapp_schema("Family Arrival Card Counter", desc, "/family-group-filing/")
             + faq_schema(faq) + web_schema(title, desc, "/family-group-filing/")
             + crumbs_schema([("Home", "/"), ("Family & Group Filing", "/family-group-filing/")])
             + forms_data_js())
    return head(title, desc, "/family-group-filing/", extra) + body

def page_mistakes():
    title = "Common Arrival Card Mistakes — And How to Avoid Them"
    desc = "Paying a look-alike site, filing too early, confusing the card with a visa: the real mistakes from every verified guide, grouped with the fix for each country."
    groups = [
        ("Paying a look-alike site", ["charging", "copycat", "look-alike", "fake", "fraudulent", "middlemen", "paid '", "impersonated"]),
        ("Confusing the card with a visa or ETA", ["not a visa", "not the visa", "does not replace", "separate", "not an entry", "does not grant", "does not change how long"]),
        ("Paper fallback that no longer exists", ["abolished", "withdrawn", "discontinued", "no paper", "paper card", "paper forms", "paper arrival"]),
        ("Second form on the way out", ["departure", "when you leave", "leaving", "exit"]),
        ("Citizens and residents assuming exemption", ["citizens file", "citizens do not", "citizens complete", "residents", "citizens included", "every traveller"]),
    ]
    sections = []
    used = set()
    for gi, (gtitle, keys) in enumerate(groups):
        items = []
        for f in FORMS:
            for note in f["notes"]:
                low = note.lower()
                if any(k in low for k in keys) and (f["slug"], note) not in used:
                    used.add((f["slug"], note))
                    items.append((f'{f["country"]} — {f["name"]}',
                                  esc(note) + f' <a href="/forms/{f["slug"]}/">Guide</a>'))
                    break
        if items:
            sections.append(section(gtitle, faq_rows(items)))
        if gi == 0:
            sections.append(ad_native())
        if gi == 2:
            sections.append(ad_300("results"))
    faq = [("What is the most common arrival-card mistake?", "Paying a look-alike website for a free form. Thailand's immigration bureau said at least 10% of foreign arrivals had used fraudulent TDAC sites. File only on the official government domain."),
           ("Can I file weeks ahead to be safe?", "Usually no. Most windows open 1 to 7 days before landing (Jamaica: 30 days) and the official form rejects earlier filings. Set a calendar reminder for the day your window opens instead.")]
    inner = f"""{''.join(sections)}
{section("Before you file", faq_rows([
    ("1. Landing date", "Count back from the day you land, not the day you leave home."),
    ("2. Official hostname", "Match the complete government domain. A payment step for a free form means you are on the wrong site."),
    ("3. Every traveller", "One filing per traveller is the default, children included."),
]))}
{section("Questions", faq_rows([(q, esc(a)) for q, a in faq]))}
<div class="related-row"><a class="btn btn-primary" href="/tools/scam-checker/">Scam Checker {icon("arrow", 17)}</a>
<a class="btn btn-secondary" href="/tools/when-to-file/">When to File</a></div>
{ad_end()}"""
    body = header("/tools/") + panel("Common mistakes", "Travel tools",
                                     "Real mistakes from every guide, grouped.", inner) + footer()
    extra = (faq_schema(faq) + web_schema(title, desc, "/common-mistakes/")
             + crumbs_schema([("Home", "/"), ("Common Mistakes", "/common-mistakes/")]))
    return head(title, desc, "/common-mistakes/", extra) + body

def page_departure_customs():
    title = "Departure, Customs & Health Forms Inside Arrival Cards"
    desc = "Which arrival cards also cover departure, customs, health or biosecurity? The exit e-Tickets, declaration bundles and health declarations, with official links."
    def rows_for(pred):
        out = []
        for f in FORMS:
            if pred(f):
                t, covers, direction = card_type(f)
                out.append(f"""<tr>
<th scope="row"><a href="/forms/{f["slug"]}/" class="table-country"><span aria-hidden="true">{flag(f)}</span>{esc(f["country"])} {icon("arrow", 14)}</a></th>
<td>{esc(f["name"])}</td><td>{esc(t)}</td><td>{esc(" · ".join(covers))}</td><td>{esc(direction)}</td>
<td><a href="{esc(f["official"])}" target="_blank" rel="noopener" class="table-domain">{esc(f["official_label"])}{icon("external", 15)}</a></td></tr>""")
        return "".join(out)
    def table(rows):
        return f'''<div class="card table-card"><div class="table-scroll">
<table class="data-table responsive">
<thead><tr><th scope="col">Country</th><th scope="col">Form</th><th scope="col">Type</th><th scope="col">Covers</th><th scope="col">Direction</th><th scope="col">Official domain</th></tr></thead>
<tbody>{rows}</tbody></table></div></div>'''
    departure = rows_for(lambda f: "exit" in card_type(f)[2] or "departure" in card_type(f)[2])
    customs = rows_for(lambda f: "Customs" in card_type(f)[1])
    health = rows_for(lambda f: "Health" in card_type(f)[1] or "Biosecurity" in card_type(f)[1] or "Quarantine" in card_type(f)[1])
    faq = [("Which arrival cards must I file again when I leave?", "The Dominican Republic e-Ticket (entry and exit), Laos LDIF (arrival and departure) and Philippines eTravel for departing Filipino passengers."),
           ("Is customs a separate form?", "In the countries listed above, no — customs answers are inside the same filing. Elsewhere, follow the officer's instructions on arrival; our checked list only claims what each guide verifies."),
           ("What about the Maldives departure declaration?", "Discontinued on 15 August 2024. IMUGA is arrival only — there is nothing to file when you leave.")]
    inner = f"""{section("Also file on departure", table(departure))}
{ad_native()}
{section("Customs inside the same form", table(customs))}
{ad_300("results")}
{section("Health, quarantine & biosecurity inside the same form", table(health))}
{section("Questions", faq_rows([(q, esc(a)) for q, a in faq]))}
<div class="related-row"><a class="btn btn-primary" href="/arrival-card-types/">Card Types {icon("arrow", 17)}</a>
<a class="btn btn-secondary" href="/forgot-arrival-card/">Forgot Arrival Card</a></div>
{ad_end()}"""
    body = header("/tools/") + panel("Departure & customs forms", "Card types",
                                     "Exit, customs and health — inside the same filing.", inner) + footer()
    extra = (faq_schema(faq) + web_schema(title, desc, "/departure-and-customs-forms/")
             + crumbs_schema([("Home", "/"), ("Departure & Customs Forms", "/departure-and-customs-forms/")])
             + itemlist_schema("Departure, customs and health arrival forms",
                               [(f["country"] + " — " + f["name"], "/forms/" + f["slug"] + "/") for f in FORMS
                                if len(card_type(f)[1]) > 1 or "exit" in card_type(f)[2] or "departure" in card_type(f)[2]]))
    return head(title, desc, "/departure-and-customs-forms/", extra) + body

def page_tools():
    title = "Free Arrival Card Tools — Scam & Window Checker"
    desc = "Free arrival-card tools grouped Check, Plan, Fix, Learn: when-to-file, scam checker, multi-leg planner, compare countries, deadline countdown and more."
    groups = [
        ("Check", [("compass", "Arrival Checker", "/#checker", "Destination + landing date → exact window."),
                   ("calendar", "When to File", "/tools/when-to-file/", "First filing day + calendar reminder."),
                   ("shield", "Scam Checker", "/tools/scam-checker/", "Test a site against official domains."),
                   ("compass", "Which Countries?", "/which-countries-require-arrival-card/", f"{len(FORMS)} verified forms in one list."),
                   ("shield", "Official Links", "/official-links/", "One government address per form."),
                   ("list", "Compare Countries", "/compare-countries/", "Pick 2–3 countries side by side."),
                   ("calendar", "Deadline Countdown", "/deadline-countdown/", "Countdown to window open/close + .ics.")]),
        ("Plan", [("calendar", "Multi-Leg Planner", "/multi-leg-planner/", "Up to 6 stops, windows in order."),
                  ("list", "Trip Checklist", "/tools/checklist/", "Printable multi-country filing schedule."),
                  ("list", "Trip Plans", "/trips/", "Popular routes in filing order."),
                  ("list", "Document Checklist", "/document-checklist/", "Have-ready list per form, tick + print."),
                  ("list", "My Trips + Pack", "/pack/", "Saved trips, printable pack, offline."),
                  ("calendar", "Compare All Forms", "/compare/", "Windows, costs, official sites.")]),
        ("Fix", [("help", "Forgot Arrival Card", "/forgot-arrival-card/", "Next step by country + situation."),
                 ("help", "Fix My Form", "/fix-my-form/", "Edit, correct, rejected — per country."),
                 ("shield", "Common Mistakes", "/common-mistakes/", "Real mistakes, grouped."),
                 ("compass", "Transit & Layover", "/transit-layover/", "Airside or entering — do you file?"),
                 ("list", "Family & Group", "/family-group-filing/", "How many forms, children included."),
                 ("help", "Dual Citizens", "/dual-citizens/", "Citizen rules per form."),
                 ("shield", "Airline Check-In", "/airline-check-in/", "Proof to show at check-in.")]),
        ("Learn", [("help", "Arrival Card vs Visa", "/arrival-card-vs-visa/", "Three documents, three clocks."),
                   ("list", "Card Types", "/arrival-card-types/", "Digital, paper, ED, e-Ticket."),
                   ("calendar", "Departure & Customs", "/departure-and-customs-forms/", "Exit, customs, health in one filing."),
                   ("list", "All Forms", "/forms/", "Every verified form by country."),
                   ("calendar", "What Changed", "/changes/", "Dated, sourced change log."),
                   ("help", "FAQ", "/faq/", "Short answers, checked facts."),
                   ("compass", "About", "/about/", "What this site is — and is not.")]),
    ]
    tabs = "".join(
        f'<button type="button" class="chip-btn{" is-selected" if i == 0 else ""}" data-tab="{name}" aria-pressed="{"true" if i == 0 else "false"}">{name}</button>'
        for i, (name, _) in enumerate(groups))
    panels = ""
    for i, (name, items) in enumerate(groups):
        cards = "".join(
            f'<a href="{href}" class="card tool-card"><div class="tool-top"><span class="tool-icon">{icon(ic)}</span>{icon("arrow", 17)}</div>'
            f'<div><h3>{esc(t)}</h3><p>{esc(x)}</p></div></a>' for ic, t, href, x in items)
        panels += f'<section class="section tool-panel" data-panel="{name}"{" hidden" if i else ""}><h2 class="section-title">{name}</h2><div class="tools-grid">{cards}</div></section>'
    inner = f"""<p class="muted">Every tool and page, grouped by job. Two clicks from anywhere: Tools → pick.</p>
<div class="chips tool-tabs" role="group" aria-label="Tool groups">{tabs}</div>
{panels}
{ad_native()}
{ad_300("results")}
<p class="muted">Facts checked {CHECKED}. Tools run in your browser — no account, no passport data.</p>
{ad_end()}
<script>
(function(){{var tabs=document.querySelectorAll('.tool-tabs .chip-btn'),panels=document.querySelectorAll('.tool-panel');
tabs.forEach(function(tab){{tab.addEventListener('click',function(){{tabs.forEach(function(x){{x.classList.remove('is-selected');x.setAttribute('aria-pressed','false');}});tab.classList.add('is-selected');tab.setAttribute('aria-pressed','true');panels.forEach(function(pn){{pn.hidden=pn.getAttribute('data-panel')!==tab.getAttribute('data-tab');}});}});}});}})();
</script>"""
    body = header("/tools/") + panel("Travel tools", "Arrival Atlas",
                                     "Check, plan, fix or learn — pick a job.", inner) + footer()
    tool_pages = [("When to File", "/tools/when-to-file/"), ("Scam Checker", "/tools/scam-checker/"),
                  ("Trip Checklist", "/tools/checklist/"), ("Multi-Leg Planner", "/multi-leg-planner/"),
                  ("Compare Countries", "/compare-countries/"), ("Deadline Countdown", "/deadline-countdown/"),
                  ("Document Checklist", "/document-checklist/"), ("Fix My Form", "/fix-my-form/"),
                  ("Dual Citizens", "/dual-citizens/"), ("Airline Check-In", "/airline-check-in/"),
                  ("Forgot Arrival Card", "/forgot-arrival-card/"), ("Trip Plans", "/trips/")]
    return head(title, desc, "/tools/", web_schema(title, desc, "/tools/")
                + itemlist_schema("Free arrival card tools", tool_pages)
                + crumbs_schema([("Home", "/"), ("Tools", "/tools/")])) + body

def page_scam_checker():
    title = "Is This Arrival Form Site a Scam? | Arrival Atlas"
    desc = f"Paste any TDAC, MDAC or arrival-form website address: instant verdict against the {len(FORMS)} official government addresses, plus a price check. Free, in-browser."
    options = "".join(f'<option value="{f["slug"]}">{esc(f["country"])} — {esc(f["name"])}</option>' for f in FORMS)
    inner = f"""<form class="card checker-card" id="sc-form" onsubmit="return false">
<label class="field-label">Website address
<input id="sc-url" placeholder="Paste a website address" class="field"></label>
<div class="verdict-actions">
<button class="btn btn-primary" type="button" id="sc-go">{icon("shield")} Check website</button>
<button type="button" class="btn btn-secondary sc-example" data-url="tdac.immigration.go.th">Official example</button>
<button type="button" class="btn btn-secondary sc-example" data-url="tdac.immigration.go.th.example.invalid">Look-alike example</button>
<button type="button" class="btn btn-secondary sc-example" data-url="example.invalid">Unknown example</button>
</div>
<div id="sc-result" aria-live="polite"></div>
<p class="muted">Runs in your browser — the address you paste is never sent anywhere. Official domains checked {CHECKED}.</p>
</form>
{ad_native()}
{section("Check a price", f'''<div class="card checker-card">
<form class="checker-form" onsubmit="return false">
<label class="field-label">Form<select id="pc-form" class="field">{options}</select></label>
<label class="field-label">Price quoted (US$)<input id="pc-price" type="number" min="0" step="0.01" placeholder="0" class="field"></label>
<button class="btn btn-primary check-btn" type="button" id="pc-go">Check price</button>
</form>
<div id="pc-result" aria-live="polite"></div>
</div>''')}
{ad_300("results")}
{section("Check before you file", faq_rows([
    ("What does this check?", f"It compares the address with the {len(FORMS)} official domains. It does not scan websites."),
    ("What if I cannot confirm?", "Use the government link in the official directory."),
]))}
{section("More answers", faq_rows([(q, esc(a)) for q, a in TOOL_FAQ_SCAM]))}
{ad_end()}"""
    body = header("/tools/") + panel("Scam Checker", "Travel tools",
                                     f"Compare a website with the {len(FORMS)} government domains.", inner) + footer()
    extra = (webapp_schema("Arrival Form Scam Checker", desc, "/tools/scam-checker/")
             + faq_schema(TOOL_FAQ_SCAM) + web_schema(title, desc, "/tools/scam-checker/")
             + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("Scam Checker", "/tools/scam-checker/")])
             + forms_data_js() + f'<script src="/assets/js/tools.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, "/tools/scam-checker/", extra) + body

def page_checklist():
    title = "Arrival Form Checklist Builder — Multi-Country, Free"
    desc = "Add up to 6 stops with arrival dates: one printable filing schedule with every arrival form's exact window, in the order the windows open. Free."
    inner = f"""<div class="card checker-card">
<div id="cl-legs" class="cl-legs"></div>
<div class="verdict-actions">
<button type="button" class="btn btn-secondary" id="cl-add">+ Add another stop</button>
<button type="button" class="btn btn-primary" id="cl-build">Build checklist {icon("arrow", 18)}</button>
</div>
<div id="cl-result" aria-live="polite"></div>
</div>
{ad_native()}
<p class="muted">Runs in your browser — no passport details, nothing stored or sent. More stops? <a href="/multi-leg-planner/">Multi-Leg Planner</a> · <a href="/document-checklist/">Document Checklist</a></p>
{ad_300("results")}
{section("Questions", faq_rows([(q, esc(a)) for q, a in TOOL_FAQ_LIST]))}
{ad_end()}"""
    body = header("/tools/") + panel("Trip Checklist", "Travel tools",
                                     "Add stops to build your filing timeline.", inner) + footer()
    extra = (webapp_schema("Arrival Form Checklist Builder", desc, "/tools/checklist/")
             + faq_schema(TOOL_FAQ_LIST) + web_schema(title, desc, "/tools/checklist/")
             + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("Trip Checklist", "/tools/checklist/")])
             + forms_data_js() + f'<script src="/assets/js/tools.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, "/tools/checklist/", extra) + body

def page_when_to_file():
    title = "When to File Your Arrival Card — Free Date Calculator"
    desc = "How many days before arrival can you submit the TDAC, MDAC, SG Arrival Card or any arrival card? Pick your form and landing date for your exact window."
    rows = []
    for i, f in enumerate(FORMS):
        wd = f.get("open_days", f["window_days"])
        opens = f'{wd} day{"s" if wd != 1 else ""} before landing' if wd is not None else "No fixed window"
        rows.append(f"""<tr>
<th scope="row"><a href="/forms/{f["slug"]}/" class="table-country"><span aria-hidden="true">{flag(f)}</span>{esc(f["country"])} — {esc(f["name"])}</a></th>
<td>{esc(opens)}</td><td>{esc(f["window_text"])}</td><td>{esc(cost_short(f))}</td></tr>""")
        if i + 1 == 10:
            rows.append(f'<tr class="ad-row"><td colspan="4">{ad_300("results")}</td></tr>')
    inner = f"""<div class="card checker-card">
<div class="checker-head"><h2 class="checker-title">Arrival card checker</h2>
<span class="free-note">{icon("shield", 17)} Free · No account</span></div>
<form class="checker-form" onsubmit="return false">
<label class="field-label">Form<select id="wf-form" class="field"></select></label>
<label class="field-label">Landing date<input type="date" lang="en-GB" id="wf-date" autocomplete="off" class="field"></label>
<button class="btn btn-primary check-btn" type="button" id="wf-check">Check dates {icon("arrow", 19)}</button>
</form>
<label class="citizen-line"><input type="checkbox" id="wf-citizen"> <span id="wf-citizen-label">I am a citizen of Thailand</span></label>
<div id="wf-result" aria-live="polite"></div>
<div class="verdict-actions">
<button type="button" class="btn btn-secondary" id="wf-ics">{icon("calendar", 18)} Add calendar reminder</button>
<button type="button" class="btn btn-secondary" id="wf-copy">Copy my filing summary</button>
<span id="wf-msg" class="muted" aria-live="polite"></span>
</div>
</div>
<p class="muted">Count back from the day you land, not the day you leave. Runs in your browser — no passport data. Facts checked {CHECKED}.</p>
{ad_native()}
{section("Every arrival card, and how early it opens", f'''<div class="card table-card"><div class="table-scroll">
<table class="data-table responsive">
<thead><tr><th scope="col">Form</th><th scope="col">Window opens</th><th scope="col">Official rule</th><th scope="col">Official cost</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div></div>''')}
{section("Questions about filing windows", faq_rows([(q, esc(a)) for q, a in WHEN_FAQ]))}
{ad_end()}"""
    body = header("/tools/") + panel("When to File", "Travel tools",
                                     "Check your filing window using your landing date.", inner) + footer()
    extra = (webapp_schema("Arrival Card Filing-Window Calculator", desc, "/tools/when-to-file/")
             + faq_schema(WHEN_FAQ) + web_schema(title, desc, "/tools/when-to-file/")
             + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("When to File", "/tools/when-to-file/")])
             + forms_data_js()
             + f'<script src="/assets/js/mytrips.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/trippack.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/when.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, "/tools/when-to-file/", extra) + body

def page_vs_visa():
    title = "Arrival Card vs Visa vs ETA — What Is the Difference?"
    desc = "Is the TDAC a visa? No. Arrival card, visa and ETA explained: what each document does, when you apply, what it costs, and which order to sort them in."
    inner = f"""<div class="card official-box"><h2 class="section-title">Answer in 10 seconds</h2>
<p class="muted">Visa = permission, sorted first. ETA = pre-travel authorisation. Arrival card = free declaration filed days before landing. None replaces another.</p></div>
<div class="card table-card"><div class="table-scroll">
<table class="data-table">
<thead><tr><th scope="col"></th><th scope="col">Arrival card</th><th scope="col">Visa</th><th scope="col">ETA / travel authorisation</th></tr></thead>
<tbody>
<tr><th scope="row">What it does</th><td>Declares arrival information.</td><td>Permission to enter or stay under specific conditions.</td><td>Pre-screens visa-exempt travellers before boarding.</td></tr>
<tr><th scope="row">When</th><td>1 to 7 days before landing, usually. Jamaica: up to 30 days.</td><td>Weeks or months ahead.</td><td>Days to weeks ahead; repeated trips.</td></tr>
<tr><th scope="row">Cost</th><td>Free for {len(FORMS) - 1} of {len(FORMS)} forms here. Aruba adds US$20.</td><td>Set by each government.</td><td>Usually a small official fee.</td></tr>
<tr><th scope="row">One per</th><td>Arrival.</td><td>Validity period.</td><td>Passport, while valid.</td></tr>
<tr><th scope="row">Examples</th><td><a href="/forms/thailand-tdac/">Thailand TDAC</a>, <a href="/forms/malaysia-mdac/">Malaysia MDAC</a>, <a href="/forms/singapore-sgac/">SG Arrival Card</a></td><td>Embassy or official e-visa systems.</td><td>ESTA, UK ETA, ETIAS — <a href="https://eta-atlas.pages.dev" target="_blank" rel="noopener">ETA Atlas</a></td></tr>
</tbody></table></div></div>
<p class="muted">Arrival card vs visa vs ETA — three different documents, three different clocks.</p>
{ad_native()}
{section("Which order?", '''<ol class="card steps-card">
<li class="step-row"><span class="step-badge">1</span><span><strong>Visa first.</strong> Longest clock. An arrival card never replaces it.</span></li>
<li class="step-row"><span class="step-badge">2</span><span><strong>Travel authorisation next.</strong> Check ETA, ESTA or ETIAS for your passport.</span></li>
<li class="step-row"><span class="step-badge">3</span><span><strong>Arrival card last.</strong> File inside its window, on the official site.</span></li>
<li class="step-row"><span class="step-badge">4</span><span><strong>Pay nobody for the card.</strong> Test any charging site first.</span></li>
</ol>''')}
{ad_300("results")}
{section("Questions travellers ask", faq_rows([(q, esc(a)) for q, a in VS_FAQ]))}
<div class="related-row"><a href="/" class="btn btn-primary">Check arrival card {icon("arrow", 17)}</a><a href="/arrival-card-types/" class="btn btn-secondary">Card Types</a></div>
{ad_end()}"""
    body = header("") + panel("Arrival card vs visa", "Travel basics",
                              "An arrival card does not replace a visa.", inner) + footer()
    extra = (faq_schema(VS_FAQ) + web_schema(title, desc, "/arrival-card-vs-visa/")
             + crumbs_schema([("Home", "/"), ("Arrival Card vs Visa", "/arrival-card-vs-visa/")]))
    return head(title, desc, "/arrival-card-vs-visa/", extra) + body

def page_forgot():
    title = "Forgot Your Arrival Card? What Happens + Fix by Country"
    desc = "Forgot the TDAC, MDAC or SG Arrival Card? What happens, paper and kiosk fallbacks by country, and the transit rule — free official links."
    options = '<option value="">Select destination</option>' + "".join(
        f'<option value="{f["slug"]}">{esc(f["country"])} — {esc(f["name"])}</option>' for f in FORMS)
    options += "".join(
        f'<option value="{f["slug"]}">{esc(f["country"])} — {esc(f["name"])}</option>' for f in FORGOT_EXTRA)
    data = {f["slug"]: {"country": f["country"], "name": f["name"], "window": f["window_text"],
            "status": f["status"], "official": f["official"], "official_label": f["official_label"],
            "tier": FORGOT_TIER.get(f["slug"], FORGOT_DEFAULT)[0], "guide": True,
            "fallback": FORGOT_TIER.get(f["slug"], FORGOT_DEFAULT)[1]} for f in FORMS}
    for f in FORGOT_EXTRA:
        data[f["slug"]] = {"country": f["country"], "name": f["name"], "window": f["window"],
            "status": f["status"], "official": f["official"], "official_label": f["official_label"],
            "tier": f["tier"], "guide": False, "fallback": f["fallback"]}
    rows = []
    all_rows = [(f["country"], f["name"], f["status"], FORGOT_TIER.get(f["slug"], FORGOT_DEFAULT)[1], f["slug"]) for f in FORMS]
    all_rows += [(f["country"], f["name"], f["status"], f["fallback"], None) for f in FORGOT_EXTRA]
    for i, (country, name, status, fallback, slug) in enumerate(all_rows):
        country_html = f'<a href="/forms/{slug}/" class="table-country">{esc(country)}</a>' if slug else esc(country)
        rows.append(f"<tr><th scope=\"row\">{country_html}</th><td>{esc(name)}</td><td>{esc(status)}</td><td>{esc(fallback)}</td></tr>")
        if i + 1 == 10:
            rows.append(f'<tr class="ad-row"><td colspan="4">{ad_300("results")}</td></tr>')
    inner = f"""<div class="card checker-card">
<form class="checker-form checker-form-2" onsubmit="return false">
<label class="field-label">Choose country<select id="fg-country" class="field">{options}</select></label>
<label class="field-label">Your situation<select id="fg-situation" class="field">
<option value="before">I forgot — flight is today / I have not boarded yet</option>
<option value="landed">I have already landed without filing</option>
<option value="transit-airside">I am only transiting (staying airside, no immigration)</option>
<option value="transit-enter">My transit clears immigration (bags, hotel, self-transfer)</option>
<option value="mistake">I filed, but with a mistake</option>
</select></label>
</form>
<div id="fg-result" role="status" aria-live="polite"></div>
<div class="verdict-actions"><button type="button" class="btn btn-secondary" id="fg-copy">Copy this verdict</button>
<span class="muted">Your pick is saved on this device only.</span></div>
</div>
<p class="muted"><strong>Answer in 10 seconds:</strong> file now on the official site if your window is open — most include arrival day. Already landed: paper/kiosk where it remains, otherwise expect delay at immigration. Airside transit usually needs nothing.</p>
{ad_native()}
<p class="muted">Three real tiers, from each form's own verified status — paper still accepted, airport kiosk/tablet backup, or no fallback stated. We do not promise a kiosk where our guide records none. Facts checked {CHECKED}.</p>
{section("How bad is forgetting, by country?", f'''<div class="card table-card"><div class="table-scroll">
<table class="data-table responsive">
<thead><tr><th scope="col">Country</th><th scope="col">Form</th><th scope="col">Status</th><th scope="col">If you forget</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div></div>''')}
{section("Questions travellers ask", faq_rows([(q, esc(a)) for q, a in FORGOT_FAQ]))}
{ad_end()}
<script>window.FORGOT={json.dumps(data)};</script>
<script>
(function(){{var c=document.getElementById('fg-country'),s=document.getElementById('fg-situation'),r=document.getElementById('fg-result');
try{{var saved=JSON.parse(localStorage.getItem('aa-forgot')||'null');if(saved){{c.value=saved.c;s.value=saved.s;}}}}catch(e){{}}
function verdict(){{var d=window.FORGOT[c.value];if(!d){{r.innerHTML='';return;}}var v='';
if(s.value==='transit-airside')v='Usually no card needed: staying in the international transit area without passing immigration is exempt in most systems, including Singapore and Thailand. If your booking forces you to collect bags or check in again, you are not airside transit — pick the next option.';
else if(s.value==='transit-enter')v='You are an arrival, so the '+d.name+' applies. File it inside its window ('+d.window.toLowerCase()+') on the official site before you travel.';
else if(s.value==='mistake')v='Check the official site for an update option first (Thailand TDAC allows updating most fields). Where a field cannot be changed, submit a fresh correct form so the latest valid submission is used, and tell the officer on arrival.';
else if(s.value==='before')v='File now on the official site — window: '+d.window+'. Most windows include arrival day, so same-day filing normally still counts. Save the confirmation before check-in; airlines may ask for it. '+d.fallback;
else v=d.fallback+' Go to the official site or the airport help/kiosk point before immigration, and expect delay.';
r.innerHTML='<div class="verdict verdict-open"><span class="badge badge-neutral">'+d.country+' · '+d.name+'</span><strong class="verdict-title">Next steps</strong><p class="verdict-text">'+v+'</p><div class="verdict-actions"><a class="btn btn-primary" href="'+d.official+'" target="_blank" rel="noopener">Go to Official Site · FREE</a>'+(d.guide?'<a class="btn btn-secondary" href="/forms/'+c.value+'/">Read guide</a><a class="btn btn-secondary" href="/tools/when-to-file/?form='+c.value+'">Exact filing dates</a>':'')+'</div></div>';
try{{localStorage.setItem('aa-forgot',JSON.stringify({{c:c.value,s:s.value}}));}}catch(e){{}}}}
c.addEventListener('change',verdict);s.addEventListener('change',verdict);verdict();
document.getElementById('fg-copy').addEventListener('click',function(){{if(navigator.clipboard)navigator.clipboard.writeText(r.textContent.trim());this.textContent='Copied';}});}})();
</script>"""
    body = header("/tools/") + panel("Forgot your arrival card?", "Travel tools",
                                     "Find your next step before you travel.", inner) + footer()
    extra = (faq_schema(FORGOT_FAQ) + web_schema(title, desc, "/forgot-arrival-card/")
             + crumbs_schema([("Home", "/"), ("Forgot Your Arrival Card", "/forgot-arrival-card/")]))
    return head(title, desc, "/forgot-arrival-card/", extra) + body

def page_changes():
    title = "Arrival Card Changes 2026: Dated, Sourced Rule Updates"
    desc = "Dated arrival-card changes with sources: India paper abolition, China online card, Vietnam pilot, Thailand TDAC scam warning and more."
    items = []
    for i, (date, heading, text, src) in enumerate(CHANGES):
        items.append(f"""<article class="card change-item" data-year="{esc(date[-4:])}">
<p class="change-date">{esc(date)}</p><h2>{esc(heading)}</h2><p>{esc(text)}</p>
<p class="src">Source: {esc(src)}</p></article>""")
        if i + 1 == 3:
            items.append(ad_native())
        if i + 1 == 8:
            items.append(ad_300("results"))
    inner = f"""<p class="muted">New systems launch, paper cards are abolished, windows shift — this dated, sourced log keeps the rest of the site honest. Facts checked {CHECKED}.</p>
<div class="chips change-tabs" role="group" aria-label="Filter changes">
<button type="button" class="chip-btn is-selected" data-year="">All changes</button>
<button type="button" class="chip-btn" data-year="recent">Recently changed</button>
<button type="button" class="chip-btn" data-year="2026">2026</button>
<button type="button" class="chip-btn" data-year="2025">2025</button>
<button type="button" class="chip-btn" data-year="2024">2024</button></div>
<div class="change-list">{''.join(items)}</div>
<div><a class="btn btn-primary" href="/official-links/">Check official links {icon("arrow", 17)}</a></div>
{ad_end()}
<script>
(function(){{var tabs=document.querySelectorAll('.change-tabs .chip-btn'),items=document.querySelectorAll('.change-item');
tabs.forEach(function(tab){{tab.addEventListener('click',function(){{tabs.forEach(function(x){{x.classList.remove('is-selected');}});tab.classList.add('is-selected');var y=tab.getAttribute('data-year');items.forEach(function(it,i){{it.style.display=(!y||(y==='recent'?i<4:it.getAttribute('data-year')===y))?'':'none';}});}});}});}})();
</script>"""
    body = header("") + panel("Changes", "Arrival Atlas",
                              f"{len(CHANGES)} verified changes, latest first.", inner) + footer()
    return head(title, desc, "/changes/", web_schema(title, desc, "/changes/")
                + crumbs_schema([("Home", "/"), ("What changed", "/changes/")])) + body

def page_trips_index():
    title = "Multi-Country Arrival Forms — Trip Plans & Windows"
    desc = "Backpacking Southeast Asia? Island-hopping the Caribbean? Each trip plan lists every arrival form on the route, in filing order, with the windows."
    cards = "".join(
        f'<a href="/trips/{t["slug"]}/" class="card tool-card"><div class="tool-top">'
        f'<span class="tool-icon">{icon("list")}</span>{icon("arrow", 17)}</div>'
        f'<div><h2>{esc(t["name"])}</h2><p>{esc(t["route"])} · {len(t["stops"])} forms, in filing order</p></div></a>'
        for t in TRIPS)
    inner = f"""<p class="muted">One country, one form at most. Many countries, a filing schedule: each window is tied to that arrival date, so forms open one by one as you travel.</p>
<div class="tools-grid">{cards}</div>
{ad_native()}
{ad_300("results")}
<p class="muted">Different route? <a href="/multi-leg-planner/">Multi-Leg Planner</a> or <a href="/tools/checklist/">build your checklist</a> stop by stop. Facts checked {CHECKED}.</p>
{ad_end()}"""
    body = header("/tools/") + panel("Trip Plans", "Travel tools",
                                     "Every form on your route, in filing order.", inner) + footer()
    return head(title, desc, "/trips/", web_schema(title, desc, "/trips/")
                + itemlist_schema("Arrival card trip plans", [(t["name"], "/trips/" + t["slug"] + "/") for t in TRIPS])
                + crumbs_schema([("Home", "/"), ("Trip plans", "/trips/")])) + body

def page_trip(t):
    title = {"southeast-asia": "Southeast Asia Arrival Cards: TDAC, MDAC, SGAC, Indonesia",
             "east-asia": "East Asia Arrival Cards: Japan, Korea, Taiwan, China",
             "south-asia-pacific": "India, Maldives, NZ Arrival Cards — Windows, Official Sites",
             "caribbean": "Caribbean Arrival Cards: Cuba, Jamaica, Aruba & More"}.get(
                 t["slug"], f'{t["name"]} — Arrival Forms | Arrival Atlas')
    desc = f'{t["name"]}: every arrival form on this route in filing order — windows, official costs and official sites, plus a free date checker.'
    if len(desc) > 165:
        desc = f'{t["name"]}: arrival forms in filing order — windows, official costs and official sites. Free checker.'
    stops = [FRM[s] for s in t["stops"]]
    timeline = "".join(
        f"""<li class="card timeline-card"><span class="flag-tile" aria-hidden="true">{flag(f)}</span>
<div class="country-main"><h3>{i + 1}. {esc(f["country"])} · {esc(f["name"])}</h3>
<p class="muted">{esc(REQ_LABEL[f["req"]])} · {esc(f["window_text"])} · {esc(cost_short(f))}</p>
<a href="{esc(f["official"])}" target="_blank" rel="noopener" class="table-domain">{esc(f["official_label"])}{icon("external", 15)}</a></div>
<a class="btn btn-secondary" href="/forms/{f["slug"]}/">Guide</a></li>"""
        for i, f in enumerate(stops))
    tips = faq_rows([(f"Tip {i + 1}", esc(x)) for i, x in enumerate(t["tips"])])
    inner = f"""{section("Filing timeline", f'<ol class="timeline-list">{timeline}</ol>')}
{ad_native()}
{section("Route tips", tips)}
{ad_300("results")}
{section("Questions", faq_rows([(q, esc(a)) for q, a in t["faq"]]))}
<div class="related-row"><a class="btn btn-primary" href="/tools/checklist/">Build checklist {icon("arrow", 17)}</a>
<a class="btn btn-secondary" href="/trips/">All Trip Plans</a></div>
{ad_end()}"""
    crumb = f'<a href="/trips/">Trip plans</a> / {esc(t["name"])}'
    body = header("/tools/") + panel(t["name"], t["route"], t["lede"], inner, crumb=crumb) + footer()
    extra = (faq_schema(t["faq"]) + web_schema(title, desc, f'/trips/{t["slug"]}/')
             + crumbs_schema([("Home", "/"), ("Trip plans", "/trips/"), (t["name"], f'/trips/{t["slug"]}/')]))
    return head(title, desc, f'/trips/{t["slug"]}/', extra) + body

def page_pack():
    title = "Your Trip Pack — Printable Checklist | Arrival Atlas"
    desc = "One printable pack per saved trip: destination, arrival date, filing-window dates and the tick-off checklist, from the same verified facts as My trips."
    inner = f"""{section("Filing timeline", '''
<div id="pack-list" class="timeline-list"></div>
<p class="muted">One printable page per saved trip: destination, arrival date, exact filing-window dates and the tick-off checklist — assembled on this device from your saved trip and the verified guide facts. After one visit it opens offline. Ticking here ticks My trips too.</p>
<p class="muted" id="pack-empty">No saved trips on this device yet — run the checker and tap Save trip, then come back here.</p>
<div class="verdict-actions no-print">
<button type="button" class="btn btn-primary" id="pack-print">Print trip pack</button>
<a href="/tools/checklist/" class="btn btn-secondary">Edit stops</a>
<a href="/" class="btn btn-secondary">Open the checker</a>
</div>''')}"""
    body = header("/tools/") + panel("Trip Pack", "Travel tools",
                                     "Your filing timeline, ready to print.", inner) + footer(ads=False, show=False)
    extra = (web_schema(title, desc, "/pack/") + crumbs_schema([("Home", "/"), ("Trip Pack", "/pack/")])
             + forms_data_js()
             + f'<script src="/assets/js/mytrips.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/trippack.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, "/pack/", extra, robots="noindex, follow") + body

def page_faq():
    title = "Arrival Cards FAQ: Free? When to File? | Arrival Atlas"
    desc = "Answers to the questions travellers ask most: Are arrival cards free? When does the TDAC window open? How do I spot a fake site? Checked 23 December 2026."
    inner = f"""{faq_rows(FIGMA_QUESTIONS)}
{ad_native()}
{section("More answers", faq_rows([(q, esc(a)) for q, a in FAQ_PAGE]))}
{ad_300("results")}
<div class="related-row"><a class="btn btn-secondary" href="/arrival-card-vs-visa/">Arrival card vs visa {icon("arrow", 17)}</a><a class="btn btn-secondary" href="/tools/">All Tools</a><a class="btn btn-secondary" href="/official-links/">Official Links</a></div>
{ad_end()}"""
    body = header("/faq/") + panel("Frequently asked questions", "Help", "Free? When? Fake site? Short answers from checked facts.", inner) + footer()
    return head(title, desc, "/faq/", faq_schema(FIGMA_QUESTIONS + FAQ_PAGE) + web_schema(title, desc, "/faq/")
                + crumbs_schema([("Home", "/"), ("FAQ", "/faq/")])) + body

def sisters():
    cards = "".join(
        f'<a class="card tool-card" href="{esc(u)}"><div class="tool-top">'
        f'<span class="tool-icon">{esc(m)}</span>{icon("external", 17)}</div>'
        f'<div><h3>{esc(n)}</h3><p>{d}</p></div></a>'
        for n, m, c, u, d in SISTERS)
    return section("Related sites", f'<div class="tools-grid">{cards}</div>')

def directory():
    groups = ""
    for gname, entries in DIRECTORY:
        items = "".join(
            f'<li><a href="{esc(u)}">{esc(n)}</a> <span>{label}</span></li>'
            for n, u, label in entries if u != BASE)
        if items:
            groups += f'<div class="dir-group"><h3>{esc(gname)}</h3><ul>{items}</ul></div>'
    return f"""<section class="section" id="all-our-websites" aria-label="All our websites">
<h2 class="section-title">All our websites</h2>
<div class="card dir-grid">{groups}</div></section>"""

def page_about():
    title = "About Arrival Atlas — What This Site Is (and Is Not)"
    desc = "Arrival Atlas is an independent, free guide to digital arrival forms. We never file forms or charge fees — we show your window and the official site."
    inner = f"""<div class="card official-box">
<p class="muted">Arrival Atlas exists because the paper arrival card is disappearing — unevenly. Country by country it becomes an online form with a window of a few days, an official address nobody remembers, and copycat sites charging for a form that is free. Thailand measured it in March 2026: at least 10% of foreign arrivals had registered through fraudulent websites.</p>
<p class="muted">We show the form, your exact window, and the one official address. Facts checked {CHECKED}.</p></div>
{faq_rows([
        ("What we do", f"Show filing windows, official costs and government domains for {len(FORMS)} arrival forms."),
        ("What we are not", "Not a government, not an agent, not immigration advice. We never file forms, charge fees, or request passport details."),
        ("How we keep it honest", "Every fact names its official source and checked-on date. The changes log records each update."),
        ("Ads on this site", "Labelled Advertisement slots keep the checker free. Ads never sit next to official or Check buttons, and there is no popunder or social bar."),
        ("Is Arrival Atlas a government website?", "No. An independent guide. Always confirm on the official site before you travel."),
    ])}
<div><a class="btn btn-primary" href="/">Open the checker {icon("arrow", 17)}</a></div>
{ad_native()}
{ad_300("results")}
{sisters()}
{directory()}
{ad_end()}"""
    body = header("") + panel("About Arrival Atlas", "Arrival Atlas",
                              "Free checker and official links for digital arrival cards.", inner) + footer()
    return head(title, desc, "/about/", web_schema(title, desc, "/about/")
                + crumbs_schema([("Home", "/"), ("About", "/about/")])) + body

def page_privacy():
    title = "Privacy Policy — Arrival Atlas"
    desc = "How Arrival Atlas handles data: checker runs in your browser, no accounts or passport data, saved trips stay on your device. Ads and analytics explained."
    inner = f"""{section("This site", faq_rows([
        ("What is saved?", "Saved trips and ticked steps stay in this browser's local storage, on this device. Deleting browser data deletes them."),
        ("What goes to government sites?", "Opening an official link takes you to that site. Arrival Atlas does not send your checker inputs."),
        ("What do we never collect?", "No names, passport numbers, dates of birth, accounts, sign-ups or contact forms."),
        ("Advertising and analytics", "Ad slots are labelled Advertisement and served by Adsterra, which may use cookies as its policy describes. Google Analytics gives anonymous, aggregated visit statistics."),
        ("Offline cache", "A service worker caches this site's own pages and scripts so your trip pack opens offline. It never holds your trip details."),
        ("Checker, scam and planner inputs", "Destination, dates and pasted website addresses are processed in your browser only. Checking stores nothing; only a trip you explicitly save is kept, on this device."),
        ("Calendar files", ".ics reminders are generated in your browser and downloaded by you. Nothing about them is sent anywhere."),
        ("External links", "Official-site and sister-site links leave Arrival Atlas. Those sites have their own privacy policies; we send them none of your checker inputs."),
        ("Cookies", "We set no account or tracking cookies of our own. Adsterra and Google Analytics may use cookies as their policies describe."),
    ]))}
<p class="muted">Privacy facts checked {CHECKED}. No ads run on this page.</p>"""
    body = header("") + panel("Privacy", "Arrival Atlas",
                              "No account. No passport data. No payments.", inner) + footer(ads=False)
    return head(title, desc, "/privacy/", web_schema(title, desc, "/privacy/")
                + crumbs_schema([("Home", "/"), ("Privacy", "/privacy/")])) + body

def page_404():
    title = "Page not found — Arrival Atlas"
    desc = "That page does not exist. Check which arrival form you need from the Arrival Atlas home page."
    inner = f"""{section("Top Forms", country_cards(FORMS[:3]))}
<div class="related-row"><a class="btn btn-primary" href="/">Open the checker {icon("arrow", 17)}</a>
<a class="btn btn-secondary" href="/forms/">All Forms</a>
<a class="btn btn-secondary" href="/which-countries-require-arrival-card/">Which Countries</a>
<a class="btn btn-secondary" href="/official-links/">Official Links</a>
<a class="btn btn-secondary" href="/tools/">Tools</a>
<a class="btn btn-secondary" href="/forgot-arrival-card/">Forgot your card?</a>
<a class="btn btn-secondary" href="/tools/scam-checker/">Scam Checker</a></div>"""
    body = header("") + panel("Page not found", "Arrival Atlas",
                              "That page landed somewhere else.", inner) + footer(ads=False)
    return head(title, desc, "/404.html", robots="noindex, nofollow", canonical=False) + body

def page_design_system():
    title = "Design System — Arrival Atlas"
    desc = "Arrival Atlas design foundations: colour, type, checker, verdicts, cards and ad slots in the exact Figma system."
    swatches = "".join(
        f'<div class="card swatch"><span style="background:{hexv}"></span><p>{name} · {hexv}</p></div>'
        for name, hexv in [("Royal", "#0066FF"), ("Deep", "#002E73"), ("Ink", "#0A1428"),
                           ("White", "#FFFFFF"), ("Mist", "#F5F8FE"), ("Official", "#E2F5EB"),
                           ("Too early", "#FFF0CF"), ("Look-alike", "#FFEBEB")])
    tomorrow = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()
    in8 = (datetime.date.today() + datetime.timedelta(days=8)).isoformat()
    past = (datetime.date.today() - datetime.timedelta(days=2)).isoformat()
    def verdict_sample(state, kind, heading, text):
        return (f'<div class="verdict verdict-{"early" if kind == "early" else "open"}">'
                f'{badge(state, kind)}<strong class="verdict-title">{heading}</strong>'
                f'<p class="verdict-text">{text}</p></div>')
    inner = f"""{section("Colour", f'<div class="swatches">{swatches}</div>')}
{section("Typography, spacing & elevation", '''<div class="card official-box">
<p class="design-display">Display · 40+</p>
<p class="section-title">Section · 26–32</p>
<p class="muted">Body · 17 · DM Sans / Plus Jakarta Sans headings</p>
<p class="muted">Space · 4 / 8 / 12 / 16 / 24 / 32 / 48</p>
<p class="muted">Radius · 14 / 20 / 24 / pill · Card and floating shadows</p>
</div>''')}
{section("Checker, fields & chips", checker_html(compact=False))}
{section("Filing verdicts", '<div class="cards-3">'
    + verdict_sample("Open now", "official", "File by tomorrow", "Window opened yesterday.")
    + verdict_sample("Too early", "early", "Opens in 6 days", "File by your landing date.")
    + verdict_sample("Past", "neutral", "Landed 2 days ago", "Check the official site for your next step.")
    + "</div>")}
{section("Domain, badges & FAQ", official_box(FORMS[0])
    + '<div class="badges-row">' + badge("Official", "official") + badge("Look-alike", "scam")
    + badge("Cannot confirm", "neutral") + "</div>" + faq_rows(FIGMA_QUESTIONS))}
{section("Cards & timeline", country_cards(FORMS[:3]) + tool_cards() + '<p class="muted">Ad slots are not shown on this page.</p>')}"""
    body = header("") + panel("Design system", "Arrival Atlas",
                              "Foundations and reusable components.", inner) + footer(ads=False)
    extra = (forms_data_js() + f'<script src="/assets/js/search.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/checker.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/mytrips.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/trippack.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, "/design-system/", extra, robots="noindex, follow") + body


# ---------------------------------------------------------------- lock feature pages (23 Dec 2026)
def lock_page(title, desc, path, tag, sub, tool_html, steps, faq, related):
    steps_html = "".join(
        f'<li class="step-row"><span class="step-badge">{i + 1}</span><span>{esc(x)}</span></li>'
        for i, x in enumerate(steps))
    rel = "".join(f'<a class="btn btn-secondary" href="{href}">{esc(label)}</a>' for label, href in related)
    inner = f"""{tool_html}
{section("How it works", f'<ol class="card steps-card">{steps_html}</ol>')}
{ad_native()}
{section("Questions", faq_rows([(q, esc(a)) for q, a in faq]))}
{ad_300("results")}
<p class="muted">Facts checked {CHECKED}. Runs in your browser — no account, no passport data.</p>
<div class="related-row">{rel}<a class="btn btn-secondary" href="/tools/">All Tools</a></div>
{ad_end()}"""
    body = header("/tools/") + panel(title.split(" — ")[0].split(" | ")[0], tag, sub, inner) + footer()
    extra = (webapp_schema(title, desc, path) + faq_schema(faq) + web_schema(title, desc, path)
             + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), (title.split(" — ")[0], path)])
             + forms_data_js()
             + f'<script src="/assets/js/mytrips.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/trippack.js?v={ASSET_V}" defer></script>\n'
             + f'<script src="/assets/js/lock-tools.js?v={ASSET_V}" defer></script>\n')
    return head(title, desc, path, extra) + body

def page_multi_leg():
    tool = """<div class="card checker-card">
<div id="ml-legs" class="cl-legs"></div>
<div class="verdict-actions">
<button type="button" class="btn btn-secondary" id="ml-add">+ Add stop (max 6)</button>
<button type="button" class="btn btn-primary" id="ml-build">Plan my stops</button>
<button type="button" class="btn btn-secondary" id="ml-save" hidden>Save to My trips / pack</button>
<span class="muted" id="ml-save-msg" aria-live="polite"></span>
</div>
<div id="ml-result" aria-live="polite"></div>
</div>"""
    return lock_page(
        "Multi-Leg Arrival Form Planner — Every Stop, Every Window",
        "Plan up to 6 stops: each arrival form's window open/close dates, status, official link and guide. Save stops to My trips and your printable pack. Free.",
        "/multi-leg-planner/", "Plan", "Every stop. Every window. In filing order.",
        tool,
        ["Add each country you land in, with its landing date (max 6 stops).",
         "Plan: see each window open/close, status, official link and guide.",
         "Save stops to My trips — they appear in your printable trip pack."],
        [("Can I file every stop before I leave?", "Only if every window is already open. Each window is tied to that stop's landing date, so later stops usually open later."),
         ("Does saving send my trip anywhere?", "No. Saved stops stay in this browser's local storage, on this device.")],
        [("Trip Checklist", "/tools/checklist/"), ("Trip Plans", "/trips/"), ("Deadline Countdown", "/deadline-countdown/")])

def page_compare_countries():
    tool = """<div class="card checker-card">
<form class="checker-form checker-form-2" id="cc-picks" onsubmit="return false"></form>
<div id="cc-result" aria-live="polite"></div>
</div>"""
    return lock_page(
        "Compare Arrival Cards by Country — Pick 2–3 Side by Side",
        "Pick 2–3 countries and compare exact arrival-card facts side by side: status, window, cost, citizen rule, type, official site. Free.",
        "/compare-countries/", "Check", "Pick 2–3 countries. Exact facts, side by side.",
        tool,
        ["Pick two countries (third optional).", "Read status, window, cost and citizen rule side by side.",
         "Open a guide or the official site from the table."],
        [("How is this different from Compare?", "Compare lists all 22 forms in one table. This page puts only your 2–3 countries side by side, fact by fact."),
         ("Are the facts the same as the guides?", "Yes — same verified data, checked " + CHECKED + ".")],
        [("Compare All Forms", "/compare/"), ("Which Countries", "/which-countries-require-arrival-card/"), ("All Forms", "/forms/")])

def page_countdown():
    tool = """<div class="card checker-card">
<form class="checker-form" onsubmit="return false">
<label class="field-label">Form<select id="dc-form" class="field"></select></label>
<label class="field-label">Landing date<input type="date" lang="en-GB" id="dc-date" class="field"></label>
<button type="button" class="btn btn-secondary" id="dc-ics">Add calendar reminder (.ics)</button>
</form>
<div id="dc-result" aria-live="polite"></div>
<p class="muted" id="dc-msg" aria-live="polite"></p>
</div>"""
    return lock_page(
        "Arrival Card Deadline Countdown — Days Until Your Window",
        "Country + landing date → countdown to your filing window opening and closing, with a calendar (.ics) reminder. Free, in-browser.",
        "/deadline-countdown/", "Check", "How many days until you can — and must — file?",
        tool,
        ["Pick your form and landing date.", "See days until the window opens, or days left to file.",
         "Download the .ics reminder for window-open morning."],
        [("Why can't I file earlier?", "Most official systems reject filings before the window opens. The countdown tells you the first day they will accept you."),
         ("What does the .ics cover?", "The day your window opens through your landing day, generated in your browser.")],
        [("When to File", "/tools/when-to-file/"), ("Multi-Leg Planner", "/multi-leg-planner/"), ("Forgot your card?", "/forgot-arrival-card/")])

def page_document_checklist():
    tool = """<div class="card checker-card">
<form class="checker-form" onsubmit="return false">
<label class="field-label">Form<select id="doc-form" class="field"></select></label>
<button type="button" class="btn btn-secondary" id="doc-print">Print checklist</button>
</form>
<div id="doc-result" aria-live="polite"></div>
</div>"""
    return lock_page(
        "Arrival Form Document Checklist — Have Ready, Tick, Print",
        "Pick a form: the exact have-ready list from its verified guide, with tick boxes and print. Free, no passport data asked.",
        "/document-checklist/", "Plan", "Have everything ready before the window opens.",
        tool,
        ["Pick your form.", "Tick each have-ready item from the guide.", "Print it and file on the official site inside the window."],
        [("Do you ask for my passport number?", "Never. This page lists what to have ready; you enter details only on the official government site."),
         ("Where does the list come from?", "Each form's verified guide — the same need list, checked " + CHECKED + ".")],
        [("Trip Checklist", "/tools/checklist/"), ("Multi-Leg Planner", "/multi-leg-planner/"), ("All Forms", "/forms/")])

def page_fix_my_form():
    tool = """<div class="card checker-card">
<form class="checker-form" onsubmit="return false">
<label class="field-label">Form<select id="fix-form" class="field"></select></label>
</form>
<div id="fix-result" aria-live="polite"></div>
</div>"""
    return lock_page(
        "Fix My Arrival Form — Edit, Correct or Re-File by Country",
        "Made a mistake, rejected, or forgot? Edit/correct guidance per country from each verified guide, with the official site. Honest where unknown.",
        "/fix-my-form/", "Fix", "Mistake, rejection or forgotten — your next step.",
        tool,
        ["Pick your form.", "Follow its edit/re-file guidance exactly.", "File the correction only on the official site."],
        [("What if my country has no update option?", "Where our guide records none, we say so honestly: check the official site, re-file if it accepts a new filing, and tell the officer on arrival."),
         ("I paid a copycat site. Now what?", "File again on the official site inside your window, then contact your card issuer about the charge.")],
        [("Forgot your card?", "/forgot-arrival-card/"), ("Common Mistakes", "/common-mistakes/"), ("Scam Checker", "/tools/scam-checker/")])

def page_dual_citizens():
    tool = """<div class="card checker-card">
<form class="checker-form" onsubmit="return false">
<label class="field-label">Destination form<select id="dual-form" class="field"></select></label>
</form>
<div id="dual-result" aria-live="polite"></div>
</div>"""
    return lock_page(
        "Dual Citizens & Arrival Cards — Do Citizens File?",
        "Holding the destination passport? Citizen filing rule per arrival form: who is exempt, who files anyway, from verified guide data.",
        "/dual-citizens/", "Fix", "Your passport, their form — do you file?",
        tool,
        ["Pick the destination form.", "Read its citizen rule: exempt, or citizens file too.",
         "Enter on the passport the rule assumes; confirm on the official site."],
        [("I hold two passports. Which rule applies?", "The rule for the passport you enter on. If you enter as a citizen where citizens are exempt, the form is not yours; where citizens file too, file it."),
         ("Residents?", "Resident rules differ per form and are stated in each guide's exemptions — open the guide from your result.")],
        [("All Forms", "/forms/"), ("Arrival Card vs Visa", "/arrival-card-vs-visa/"), ("Family & Group", "/family-group-filing/")])

def page_airline_checkin():
    tool = """<div class="card checker-card">
<form class="checker-form" onsubmit="return false">
<label class="field-label">Destination form<select id="air-form" class="field"></select></label>
</form>
<div id="air-result" aria-live="polite"></div>
</div>"""
    return lock_page(
        "Airline Check-In & Arrival Cards — Proof to Show",
        "Will the airline ask for your arrival card at check-in? Required-form guidance per country: file in the window, show the confirmation.",
        "/airline-check-in/", "Fix", "What to show at check-in, by destination.",
        tool,
        ["Pick your destination form.", "File inside its window on the official site.",
         "Keep the confirmation/QR on your phone for check-in and immigration."],
        [("Do all airlines check?", "Practice varies by route and airline and is not stated for every airline — we say so honestly. Required forms should always be filed in the window regardless."),
         ("What proof do I show?", "The official confirmation or QR code, saved offline on your phone before check-in.")],
        [("Forgot your card?", "/forgot-arrival-card/"), ("Official Links", "/official-links/"), ("Scam Checker", "/tools/scam-checker/")])

# ---------------------------------------------------------------- main
def fix_ads_html(html, site):
    """Neutralised 23 Dec 2026: slots are placed exactly in templates per
    Figma positions + ads plan. This post-processor only cache-busts assets;
    it must never move, insert or delete an ad slot again."""
    import re as _re
    html = _re.sub(r'ads\.js(\?v=[^"\']*)?', f'ads.js?v={ASSET_V}', html)
    html = _re.sub(r'style\.css(\?v=[^"\']*)?', f'style.css?v={ASSET_V}', html)
    return html

def write(path, html):
    if isinstance(html, str) and ('ad-slot' in html or 'ads.js' in html or 'style.css' in html):
        html = fix_ads_html(html, 'arrival-atlas')
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    return path


def llms_txt():
    """llms.txt from the same verified FORMS/TRIPS data — no new claims."""
    lines = ["# Arrival Atlas", "",
             f"> Free checker and guide to digital arrival cards for {len(FORMS)} countries: which form you need, your exact filing window, the official cost, and the one official government site. Facts checked {CHECKED}.",
             "",
             "Arrival Atlas is an independent guide, not a government. It never files a form for anyone and never charges anything. "
             "Official arrival forms are free; the one exception is Aruba, whose official portal also collects a US$20 sustainability fee. "
             "An arrival card is a declaration filed close to travel — it is not a visa or travel authorisation. "
             "General information only, not immigration advice; always confirm on the official site before you travel.", "",
             "## Start here", "",
             f"- [Arrival card checker]({BASE}/): Do you need an arrival card? Pick destination + landing date for the exact filing window.",
             f"- [Which countries require a digital arrival card]({BASE}/which-countries-require-arrival-card/): the {len(FORMS)}-country master list.",
             f"- [All forms by country]({BASE}/forms/): every verified form, status, window and official cost.",
             f"- [Official links]({BASE}/official-links/): one official government address per form — beware paid look-alike sites.",
             f"- [Forgot your arrival card?]({BASE}/forgot-arrival-card/): what happens and the fix, by country.",
             f"- [Compare all arrival cards]({BASE}/compare/): windows, costs and official sites side by side.", "",
             "## Country guides", ""]
    for f in FORMS:
        lines.append(f'- [{f["country"]} — {f["full"]} ({f["name"]})]({BASE}/forms/{f["slug"]}/): '
                     f'{REQ_LABEL[f["req"]]}. Window: {f["window_text"]}. Official cost: {f["cost"]}. Official site: {f["official"]}')
    lines += ["", "## Tools", "",
              f"- [All tools]({BASE}/tools/): when to file, scam checker, checklist, planners.",
              f"- [When to file]({BASE}/tools/when-to-file/): exact first filing day + calendar reminder.",
              f"- [Scam checker]({BASE}/tools/scam-checker/): test a website against official domains.",
              f"- [Trip checklist]({BASE}/tools/checklist/): printable multi-country filing schedule.",
              f"- [Multi-leg planner]({BASE}/multi-leg-planner/): up to 6 stops, every window in filing order.",
              f"- [Compare countries]({BASE}/compare-countries/): pick 2-3 countries, exact facts side by side.",
              f"- [Deadline countdown]({BASE}/deadline-countdown/): days until your window opens or closes.",
              f"- [Document checklist]({BASE}/document-checklist/): have-ready list per form.",
              f"- [Fix my form]({BASE}/fix-my-form/): edit, correct or re-file guidance by country.",
              f"- [Dual citizens]({BASE}/dual-citizens/): citizen filing rule per form.",
              f"- [Airline check-in]({BASE}/airline-check-in/): proof to show at check-in.", "",
              "## Guides", "",
              f"- [Arrival card vs visa vs ETA]({BASE}/arrival-card-vs-visa/)",
              f"- [Arrival card types]({BASE}/arrival-card-types/): digital, paper, ED, e-Ticket explained.",
              f"- [Transit and layover]({BASE}/transit-layover/): airside or entering — do you file?",
              f"- [Family and group filing]({BASE}/family-group-filing/): how many forms?",
              f"- [Common mistakes]({BASE}/common-mistakes/)",
              f"- [Departure, customs and health forms]({BASE}/departure-and-customs-forms/)",
              f"- [What changed]({BASE}/changes/): dated, sourced change log.",
              f"- [FAQ]({BASE}/faq/)", "",
              "## Trip plans", "",
              f"- [All trip plans]({BASE}/trips/): multi-country routes, forms in filing order.", ""]
    for t in TRIPS:
        lines.append(f'- [{t["name"]}]({BASE}/trips/{t["slug"]}/): {t["route"]} — forms in filing order.')
    lines += ["", "## About", "",
              f"- [About Arrival Atlas]({BASE}/about/)",
              f"- [Privacy]({BASE}/privacy/)",
              f"- [Sitemap]({BASE}/sitemap.xml)", ""]
    return "\n".join(lines)

def main():
    urls = []
    def emit(path, html, url):
        write(path, html); urls.append(url)
    emit("index.html", page_home(), "/")
    emit("forms/index.html", page_forms_index(), "/forms/")
    for f in FORMS:
        emit(f'forms/{f["slug"]}/index.html', page_form(f), f'/forms/{f["slug"]}/')
    emit("compare/index.html", page_compare(), "/compare/")
    emit("changes/index.html", page_changes(), "/changes/")
    emit("official-links/index.html", page_official_links(), "/official-links/")
    emit("trips/index.html", page_trips_index(), "/trips/")
    for t in TRIPS:
        emit(f'trips/{t["slug"]}/index.html', page_trip(t), f'/trips/{t["slug"]}/')
    emit("pack/index.html", page_pack(), "/pack/")
    emit("tools/index.html", page_tools(), "/tools/")
    emit("tools/scam-checker/index.html", page_scam_checker(), "/tools/scam-checker/")
    emit("tools/checklist/index.html", page_checklist(), "/tools/checklist/")
    emit("tools/when-to-file/index.html", page_when_to_file(), "/tools/when-to-file/")
    emit("multi-leg-planner/index.html", page_multi_leg(), "/multi-leg-planner/")
    emit("compare-countries/index.html", page_compare_countries(), "/compare-countries/")
    emit("deadline-countdown/index.html", page_countdown(), "/deadline-countdown/")
    emit("document-checklist/index.html", page_document_checklist(), "/document-checklist/")
    emit("fix-my-form/index.html", page_fix_my_form(), "/fix-my-form/")
    emit("dual-citizens/index.html", page_dual_citizens(), "/dual-citizens/")
    emit("airline-check-in/index.html", page_airline_checkin(), "/airline-check-in/")
    emit("arrival-card-vs-visa/index.html", page_vs_visa(), "/arrival-card-vs-visa/")
    emit("arrival-card-types/index.html", page_card_types(), "/arrival-card-types/")
    emit("transit-layover/index.html", page_transit(), "/transit-layover/")
    emit("family-group-filing/index.html", page_family(), "/family-group-filing/")
    emit("common-mistakes/index.html", page_mistakes(), "/common-mistakes/")
    emit("departure-and-customs-forms/index.html", page_departure_customs(), "/departure-and-customs-forms/")
    emit("forgot-arrival-card/index.html", page_forgot(), "/forgot-arrival-card/")
    emit("which-countries-require-arrival-card/index.html", page_which_countries(), "/which-countries-require-arrival-card/")
    emit("faq/index.html", page_faq(), "/faq/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("design-system/index.html", page_design_system())
    write("404.html", page_404())
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n' for u in urls if u != "/pack/")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write("llms.txt", llms_txt())
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + design-system + 404")

if __name__ == "__main__":
    main()
