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
CHECKED = "4 December 2026"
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
]

FRM = {f["slug"]: f for f in FORMS}

# ---------------------------------------------------------------- changes log
CHANGES = [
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
 ("What is a digital arrival card?", "It is the online replacement for the paper arrival card you used to fill in on the plane. A growing list of countries — Thailand, Malaysia, India, Indonesia and more — now want it filed online before you arrive, inside a short window of 1 to 7 days. It is a declaration about you and your trip, not a visa."),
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
 dict(slug="caribbean", name="The Caribbean Set", route="Cuba · Dominican Republic · Aruba · Curaçao · Barbados",
      lede="Five island forms, all free — with one honest exception. Aruba's portal collects a real US$20 sustainability fee alongside its free form, which is exactly the crack that $80–100 middleman sites widen.",
      stops=["cuba-dviajeros", "dominican-republic-eticket", "aruba-ed-card", "curacao-di-card", "barbados-travel-form"],
      tips=["Departure forms in this atlas's set: the Dominican Republic e-Ticket is needed again when you leave, the Philippines eTravel covers departing Filipino passengers, and Laos's LDIF is filed again before departure.",
            "In Aruba, know the number before you start: $20 total, under-8s exempt, and repeat travellers re-entering within one year of their last visit are exempt. Any other figure means you have left the official portal.",
            "Cuba's D'Viajeros QR is checked by airlines before boarding — file it at home, not in the check-in queue."],
      faq=[("Which Caribbean form costs money?", "Only Aruba's, and only the sustainability fee inside the official form: US$20 for most air arrivals, with repeat travellers re-entering within one year of their last visit exempt. The forms themselves — all five — are free."),
           ("Do cruise passengers file these?", "Island-hopping by ship is handled through the cruise line's manifests in most cases; Aruba's sustainability fee explicitly exempts cruise passengers. Flying in is when these forms are yours to file.")]),
]

TRIP = {t["slug"]: t for t in TRIPS}

# ---------------------------------------------------------------- templates
def head(title, desc, path, extra="", robots="index, follow", canonical=True):
    canonical_tag = f'<link rel="canonical" href="{BASE}{path}">' if canonical else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script>document.documentElement.classList.add('js');</script>
<script src="/assets/js/motion.js" defer></script>
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-DSLHNBLJFQ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-DSLHNBLJFQ');</script>
{canonical_tag}
<meta property="og:site_name" content="Arrival Atlas">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Arrival Atlas — digital arrival forms, filing windows and official links">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="twitter:image:alt" content="Arrival Atlas — digital arrival forms, filing windows and official links">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=trip20dec">
{extra}</head>
"""

def header(current):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><span class="logo-mark">{LOGO}</span>Arrival Atlas</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
"""

def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters wrap">
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""

# ---------------------------------------------------------------- fleet directory
# "All our websites" — the complete live fleet (FLEET_DIRECTORY_SPEC, 5 Dec 2026).
# This site is excluded from its own directory (matched on BASE); WebMint, the
# hub, is always the last entry. Sits ALONGSIDE the Related sites section above.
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

def directory():
    groups = ""
    for gname, entries in DIRECTORY:
        items = "".join(
            f'<li><a href="{u}">{n}</a> <span>{label}</span></li>'
            for n, u, label in entries if u != BASE)
        if items:
            groups += f'<div class="dir-group"><h3>{gname}</h3><ul>{items}</ul></div>'
    return f"""<section class="directory wrap" id="all-our-websites" aria-label="All our websites">
  <h2>All our websites</h2>
  <div class="dir-grid">{groups}</div>
</section>
"""

def footer(smartlink=' · <a href="https://araplhn.org/4/a8f63fe529d7d2ade74c86ec7f2a3442" target="_blank" rel="sponsored noopener">Sponsored</a>', ads=True):
    ads_script = '<script src="/assets/js/ads.js" defer></script>' if ads else ''
    return f"""{sisters()}
<footer class="site-footer">
  <div class="wrap foot-in">
    <p><strong>Arrival Atlas</strong> — every arrival form, one trip check. An independent guide, not a government website. We never file forms and never charge for anything: we show you the form you need, your filing window, and the official address.</p>
    <p class="foot-links"><a href="/forms/">All forms</a> · <a href="/compare/">Compare</a> · <a href="/trips/">Trip plans</a> · <a href="/tools/">Tools</a> · <a href="/tools/when-to-file/">When to file</a> · <a href="/arrival-card-vs-visa/">Arrival card vs visa</a> · <a href="/forgot-arrival-card/">Forgot your card?</a> · <a href="/which-countries-require-arrival-card/">Which countries?</a> · <a href="/changes/">What changed</a> · <a href="/official-links/">Official links</a> · <a href="/faq/">FAQ</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a>{smartlink}</p>
    <p class="foot-note">Facts checked on {CHECKED}. Filing windows and rules change often — always confirm on the official site before you travel.</p>
  </div>
</footer>
<a class="sticky-cta" href="/#checker">Check your trip →</a>
{ads_script}
</body>
</html>
"""

AD_TOP = '<div class="ad-slot wrap" data-slot="page-top"></div>\n'
AD_BOT = '<div class="ad-slot wrap" data-slot="page-bottom"></div>\n'
# Results-screen slot (Wave 3 ads placement): sits after the interactive
# result a visitor came for — checker verdict, generated checklist, scam
# verdict. Never covers content, always labelled, reuses the existing
# 300x250 unit (see ads.js). No popunder, no social bar — ever.
AD_RES = '<div class="ad-slot wrap" data-slot="results"></div>\n'

def faq_html(items, level=3):
    return "".join(f'<div class="faq-item"><h{level}>{q}</h{level}><p>{a}</p></div>' for q, a in items)

def faq_schema(items):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def web_schema(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebPage", "name": name,
            "description": desc, "url": BASE + path, "dateModified": BUILD_DATE,
            "isPartOf": {"@type": "WebSite", "name": "Arrival Atlas", "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def crumbs_schema(items):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n,
                                 "item": BASE + u} for i, (n, u) in enumerate(items)]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

REQ_CLASS = {"required": "chip-need", "optional": "chip-border", "pilot": "chip-future"}
REQ_LABEL = {"required": "Required", "optional": "Optional — faster", "pilot": "Pilot — rolling out"}


def itemlist_schema(name, items):
    data = {"@context": "https://schema.org", "@type": "ItemList", "name": name,
            "numberOfItems": len(items),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + u}
                                for i, (n, u) in enumerate(items)]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def howto_schema(f):
    import re as _re
    steps = [_re.sub(r"<[^>]+>", "", x) for x in f["steps"]]
    data = {"@context": "https://schema.org", "@type": "HowTo",
            "name": f'How to fill the {f["name"]} ({f["country"]})',
            "description": f'File the {f["full"]} on the official site. Rule: {f["window_text"]}. Official cost: {f["cost"]}.',
            "step": [{"@type": "HowToStep", "position": i + 1, "text": t} for i, t in enumerate(steps)]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def webapp_schema(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebApplication", "name": name,
            "description": desc, "url": BASE + path, "applicationCategory": "TravelApplication",
            "operatingSystem": "Any (web browser)",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def cost_short(f):
    return "Free" if f["cost"] == "Free" else "Form free + US$20 sustainability fee"

def quick_answer(f):
    return f"""  <div class="quick-answer" aria-label="Quick answer">
    <p class="qa-title">Quick answer — {f["name"]}</p>
    <div class="qa-grid">
      <div><span>Is it free?</span><strong>{cost_short(f)}</strong></div>
      <div><span>When do I file?</span><strong>{f["window_text"]}</strong></div>
      <div><span>Who files?</span><strong>{REQ_LABEL[f["req"]]}</strong></div>
      <div><span>Where?</span><strong><a href="{f["official"]}" target="_blank" rel="noopener">{f["official_label"]}</a></strong></div>
    </div>
    <p class="qa-foot">Not a visa. <a href="/tools/when-to-file/?form={f["slug"]}">Work out your exact filing dates →</a> · <a href="/arrival-card-vs-visa/">Arrival card vs visa</a> · General information only — confirm on the official site before you travel.</p>
  </div>
"""

def weekday_table(f):
    wd = f.get("open_days", f["window_days"])
    if wd is None:
        return f"""  <h2>When should you file the {f["name"]}?</h2>
  <p>There is no fixed filing window to count back from: {f["window_text"].lower()}. File once your flights are confirmed, and do not leave it to the airport queue. The <a href="/tools/when-to-file/?form={f["slug"]}">filing-window calculator</a> gives you the same answer for your own arrival date.</p>
"""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    rows = "".join(
        f'<tr><td>{d}</td><td>{days[(i - wd) % 7]}</td><td>{d} (arrival day)</td></tr>'
        for i, d in enumerate(days))
    return f"""  <h2>If you land on a Monday, when do you file the {f["name"]}?</h2>
  <p>Count back from the day you <strong>land in {f["country"]}</strong> — not the day you leave home. On an overnight flight those are different days, and counting from departure is how travellers file too early and get rejected.</p>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>You land on</th><th>Earliest you can file</th><th>Latest</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <p class="muted">Calendar-day guide from the rule above ({f["window_text"]}). Where the official rule is set in hours, your arrival time matters too — confirm on the official site. For your exact dates, use the <a href="/tools/when-to-file/?form={f["slug"]}">filing-window calculator</a>.</p>
"""

def form_card(f):
    return (f'<a class="sys-card" href="/forms/{f["slug"]}/">'
            f'<span class="sys-dest">{f["country"]} · {f["region"]}</span>'
            f'<span class="sys-name">{f["name"]}</span>'
            f'<span class="sys-status">{REQ_LABEL[f["req"]]} · {f["cost"]}</span>'
            f'<span class="sys-go">Your window &amp; the official site →</span></a>')

# ---------------------------------------------------------------- pages
def page_home():
    cards = "".join(form_card(f) for f in FORMS)
    changes = ""
    for date, title, body, src in CHANGES[:4]:
        changes += (f'<article class="change-item"><p class="change-date">{date}</p>'
                    f'<h3>{title}</h3><p>{body}</p><p class="src">Source: {src}</p></article>')
    board = ""
    for f in FORMS:
        if f["req"] != "required":
            continue
        wd = f'{f["window_days"]}d window' if f["window_days"] else "Before check-in"
        board += (f'<a class="board-row" href="/forms/{f["slug"]}/"><span class="board-dest">{f["country"]}</span>'
                  f'<span class="board-form">{f["name"]}</span><span class="board-win">{wd}</span>'
                  f'<span class="board-pill">FREE</span></a>')
    data_js = ("<script>window.FORMS=" + json.dumps(
        [{"slug": f["slug"], "name": f["name"], "country": f["country"],
          "wd": f.get("open_days", f["window_days"]), "req": f["req"], "cost": f["cost"],
          "citizen": f["citizen"], "window_text": f["window_text"],
          "official": f["official"], "official_label": f["official_label"]}
         for f in FORMS]) + ";</script>\n")
    title = "Digital Arrival Cards: TDAC, MDAC, SGAC — Free Checker"
    desc = "Which digital arrival card do you need? TDAC, MDAC, SG Arrival Card and 17 more — your exact filing window and the one official free site. No account."
    body = f"""{header("/")}
<main id="main" tabindex="-1">
<section class="hero">
  <div class="wrap">
    <h1>Land with your arrival form <span class="hl">already filed — free.</span></h1>
    <p class="lede">Thailand, Malaysia, India, Indonesia and 16 more countries want a free online form filed before you land. Copycat sites charge US$10–90 for it. Pick your destination and arrival date — we show the form, your exact filing window, and the official address.</p>
  <div class="search-box"><label class="search-label" for="site-search">Search a country or form</label><input id="site-search" class="search-input" type="search" placeholder="Try Malaysia, MDAC or Thailand" autocomplete="off"><div id="search-results" class="search-results" role="listbox" aria-label="Search results"></div></div>
    <div class="proof" aria-label="Arrival Atlas in numbers"><div class="stat"><strong>20</strong><span>arrival forms covered</span></div><div class="stat"><strong>24 hours</strong><span>shortest filing window — New Zealand</span></div><div class="stat"><strong>US$0</strong><span>official cost of 19 of 20 forms — Aruba adds a US$20 fee</span></div></div>
  </div>
  <div class="wrap">
    <div class="checker" id="checker">
      <h2>Check your trip</h2>
  <div class="checker-grid">
    <label>Where are you arriving?
      <select id="ck-form"></select></label>
    <label>Your arrival date
      <input type="date" id="ck-date"></label>
  </div>
  <label class="ck-check"><input type="checkbox" id="ck-citizen"> <span id="ck-citizen-label">I am a citizen of the destination country</span></label>
  <div id="ck-result" class="ck-result" aria-live="polite"></div>
  <p class="mt-save-row"><button type="button" class="btn btn-alt" id="ck-save">Save this trip to My trips</button> <span id="ck-save-msg" class="muted" aria-live="polite"></span></p>
  <p class="muted">The checker runs entirely in your browser and never asks for passport details. Checking stores nothing — a trip is only saved, on this device, when you tap the save button.</p>
</div>
    <div class="trip-panel" aria-label="Example trip checklist: Malaysia MDAC">
      <div class="tp-head"><p class="eyebrow">A real trip checklist</p><span class="chip chip-need">Required</span></div>
      <h3>Malaysia — MDAC</h3>
      <p class="tp-sub">Malaysia Digital Arrival Card · compulsory for foreign citizens since 1 January 2024 · free</p>
      <ul class="tp-list">
        <li><span class="tp-box" aria-hidden="true"></span><span><strong>File inside the window:</strong> within the 3 days before arrival, including the submission day — a 10 December arrival files from 8 December.</span></li>
        <li><span class="tp-box" aria-hidden="true"></span><span><strong>Have ready:</strong> your passport, your travel dates and flight details, and your address in Malaysia.</span></li>
        <li><span class="tp-box" aria-hidden="true"></span><span><strong>File only on the official site:</strong> imigresen-online.imi.gov.my — every other address is a commercial copy.</span></li>
        <li><span class="tp-box" aria-hidden="true"></span><span><strong>Keep the confirmation:</strong> some travellers are asked for the MDAC PIN or email at the gate.</span></li>
        <li><span class="tp-box" aria-hidden="true"></span><span><strong>Repeat for every entry:</strong> file a fresh MDAC for each trip to Malaysia.</span></li>
      </ul>
      <p class="tp-foot">Every item comes from our <a href="/forms/malaysia-mdac/">Malaysia MDAC guide</a>. Run the check above, save the trip, and My trips builds a checklist like this for your destination.</p>
    </div>
  </div>
{AD_RES}</section>
<div class="scam-strip"><div class="wrap"><strong>SCAM ALERT:</strong> Thai Immigration measured at least 10% of arrivals registering through fraudulent TDAC sites in March 2026. Every form here is free on its official site — <a href="/tools/scam-checker/">test any website address before you trust it →</a></div></div>
{AD_TOP}
<section class="reveal band band-tint"><div class="wrap">
  <p class="eyebrow">02 · Arrivals board</p>
  <h2>Required arrival forms at a glance</h2>
  <div class="board" aria-label="Required arrival forms at a glance">
    <div class="board-head"><span>ARRIVALS BOARD</span><span>Window · Official cost</span></div>
    {board}
  </div>
</div></section>
<section class="reveal band"><div class="wrap my-trips" id="my-trips">
  <p class="eyebrow">03 · Saved trips</p>
  <h2>My trips</h2>
  <p>Every trip you save gets its own filing checklist — the form, the one official address, and the exact day your filing window opens — built only from the verified facts on that destination's guide page. Tick steps off as you file. Each trip also gets a <a href="/pack/">printable trip pack</a> and a calendar file (.ics) for the day its window opens — and after one visit, the pack opens offline too, so it works at the airport with no signal.</p>
  <p class="muted"><strong>Saved on this device only.</strong> Your trips live in this browser's local storage: no account, nothing sent to us, nothing synced. Clearing your browser data deletes them. Always confirm on the official site before you travel.</p>
  <div id="mt-list"></div>
  <p class="muted" id="mt-empty">No saved trips yet — run the check above and tap “Save this trip to My trips”.</p>
</div></section>
<section class="reveal band"><div class="wrap">
  <p class="eyebrow">04 · All forms</p>
  <h2>All twenty forms, at a glance</h2>
  <div class="sys-grid">{cards}</div>
</div></section>
<section class="reveal band band-tint"><div class="wrap">
  <p class="eyebrow">05 · What changed</p>
  <h2>Latest changes</h2>
  <div class="change-list">{changes}</div>
  <p><a class="btn" href="/changes/">See every change →</a></p>
</div></section>
<section class="reveal band"><div class="wrap">
  <p class="eyebrow">06 · How it works</p>
  <h2>How Arrival Atlas works</h2>
  <div class="steps-grid">
    <div class="step"><span class="step-n">1</span><h3>Check</h3><p>Pick your destination and arrival date above. We name the form and compute your personal filing window — the day it opens and the day it closes.</p></div>
    <div class="step"><span class="step-n">2</span><h3>Wait for the window</h3><p>Most forms only open 1–7 days before arrival. Filing early is impossible, not just unnecessary — so the window, not the form, is what to plan around.</p></div>
    <div class="step"><span class="step-n">3</span><h3>File officially — free</h3><p>Every form here is filed on one official government address, and every one is free (Aruba's separate $20 sustainability fee is the one exception, stated plainly). We never file forms ourselves.</p></div>
  </div>
</div></section>
<section class="reveal band band-tint"><div class="wrap">
  <p class="eyebrow">07 · Free tools</p>
  <h2>Free traveller tools</h2>
  <div class="tool-grid">
    <a class="tool-card" href="/tools/when-to-file/"><span class="tool-tag">Filing-window calculator</span><h3>When can I file?</h3><p>Pick a form and your landing date for the exact window-open day, open-now status, a copyable summary and a calendar (.ics) reminder.</p><span class="sys-go">Work out my dates →</span></a>
    <a class="tool-card" href="/tools/scam-checker/"><span class="tool-tag">Scam shield</span><h3>Is this site a scam?</h3><p>Paste any arrival-form website address and get a verdict against the 20 official government addresses — plus a price check: tell us what a site quoted you and we compare it with the official cost (free).</p><span class="sys-go">Test a website →</span></a>
    <a class="tool-card" href="/forgot-arrival-card/"><span class="tool-tag">Forgot it?</span><h3>Forgot your arrival card?</h3><p>What happens if you don't fill it in — paper and kiosk fallbacks by country, the transit rule, and the same-day fix on the official site.</p><span class="sys-go">Get my verdict →</span></a>
    <a class="tool-card" href="/tools/checklist/"><span class="tool-tag">Multi-leg trips</span><h3>Trip checklist builder</h3><p>Going to more than one country? Add up to 6 stops with their arrival dates and get one filing schedule — every form, its exact window, in the order the windows open — ready to print.</p><span class="sys-go">Build my checklist →</span></a>
    <a class="tool-card" href="/tools/when-to-file/"><span class="tool-tag">Filing-window calculator</span><h3>When can I file?</h3><p>Pick a form and your landing date: the exact day your window opens, whether it is open now, a copyable summary and a calendar file for that morning.</p><span class="sys-go">Work out my dates →</span></a>
    <a class="tool-card" href="/arrival-card-vs-visa/"><span class="tool-tag">Not a visa</span><h3>Arrival card vs visa vs ETA</h3><p>Three different documents, three different clocks. Which ones your trip needs, in which order — and why an arrival card never replaces a visa.</p><span class="sys-go">Tell them apart →</span></a>
    <a class="tool-card" href="/compare/"><span class="tool-tag">All 20 forms</span><h3>Compare every form</h3><p>Windows, costs and official addresses for all twenty arrival forms side by side — the fastest way to see which clock your trip runs on.</p><span class="sys-go">See the table →</span></a>
    <a class="tool-card" href="/#my-trips"><span class="tool-tag">Saved on this device</span><h3>My trips</h3><p>Save a destination and arrival date and get a personal filing checklist for that trip — form, official address, and the day your window opens. Stored only in your browser.</p><span class="sys-go">See my trips →</span></a>
  </div>
</div></section>
<section class="reveal band"><div class="wrap">
  <p class="eyebrow">08 · Questions</p>
  <h2>Common questions</h2>
  <p>Are arrival cards really free? When does your filing window open, and how do you spot a fake filing site? Short, plain answers to the questions travellers ask most.</p>
  <p><a class="btn" href="/faq/">See all frequently asked questions →</a></p>
</div></section>
{AD_BOT}
<section class="reveal closing"><div class="wrap">
  <p class="eyebrow eyebrow-light">Before you fly</p>
  <h2>Land with your arrival form already filed — free.</h2>
  <p>Pick your destination and arrival date: we show you the form, work out your exact filing window, and link only to the official government address.</p>
  <p><a class="btn btn-light" href="/#checker">Check your trip →</a></p>
  <p class="closing-note">Filing windows and rules change often — always confirm on the official site before you travel.</p>
</div></section>
{directory()}
</main>
{footer()}
"""
    extra = web_schema("Arrival Atlas", desc, "/") + data_js + \
        '<script src="/assets/js/search.js" defer></script>\n' \
        '<script src="/assets/js/checker.js" defer></script>\n' \
        '<script src="/assets/js/mytrips.js" defer></script>\n' \
        '<script src="/assets/js/trippack.js" defer></script>\n'
    return head(title, desc, "/", extra) + body

def page_forms_index():
    rows = ""
    for f in FORMS:
        rows += (f'<tr><td><a href="/forms/{f["slug"]}/"><strong>{f["name"]}</strong></a></td>'
                 f'<td>{f["country"]}</td><td>{REQ_LABEL[f["req"]]}</td>'
                 f'<td>{f["window_text"]}</td><td>{f["cost"]}</td></tr>')
    title = "Digital Arrival Cards by Country — Free Official List"
    desc = "Every digital arrival form in one list: Thailand TDAC, Malaysia MDAC, Singapore SGAC, India e-Arrival, NZTD and 15 more — status, window, official cost."
    body = f"""{header("/forms/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>All digital arrival forms</h1>
  <p class="lede">Twenty countries have moved the arrival card online. Here is each form — whether it is required, when its filing window opens, and what it officially costs. Open any form for the full guide: who files, who is exempt, what you need, and the one official address.</p>
  <div class="search-box"><label class="search-label" for="site-search">Search a country or form</label><input id="site-search" class="search-input" type="search" placeholder="Try Malaysia, MDAC or Thailand" autocomplete="off"><div id="search-results" class="search-results" role="listbox" aria-label="Search results"></div></div>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>Form</th><th>Country</th><th>Status</th><th>Filing window</th><th>Official cost</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <p class="muted">Windows and statuses checked on {CHECKED} against official sources. If a website quotes you a price for any of these forms, it is not the government — Aruba's US$20 sustainability fee, collected inside its official form, is the only official charge on this page.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/forms/", itemlist_schema("Digital arrival cards by country", [(f['country'] + ' — ' + f['name'], '/forms/' + f['slug'] + '/') for f in FORMS]) + web_schema(title, desc, "/forms/") + crumbs_schema([("Home", "/"), ("All Forms", "/forms/")]) + '<script src="/assets/js/search.js" defer></script>\n') + body

def page_form(f):
    steps = "".join(f"<li>{x}</li>" for x in f["steps"])
    notes = "".join(f"<li>{x}</li>" for x in f["notes"])
    others = "".join(form_card(o) for o in FORMS if o["region"] == f["region"] and o["slug"] != f["slug"])
    if not others:
        others = "".join(form_card(o) for o in FORMS if o["slug"] != f["slug"])[:0] or \
                 "".join(f'<a class="mini-card" href="/forms/{o["slug"]}/"><strong>{o["name"]}</strong><span>{o["country"]}</span></a>'
                         for o in FORMS if o["slug"] != f["slug"])
    base = f["full"]
    suffix = f'({f["name"]})'
    if base.endswith(suffix): base = base[: -len(suffix)].strip()
    title_name = f["name"] if f["name"].lower().startswith(f["country"].lower()) else f'{f["country"]} {f["name"]}'
    SHORT = {"barbados-travel-form": "Barbados Travel Form", "dominican-republic-eticket": "Dominican Republic e-Ticket",
             "aruba-ed-card": "Aruba TRIP (ED Card)", "indonesia-all-indonesia": "Indonesia All Indonesia Card", "south-korea-e-arrival": "South Korea e-Arrival Card"}
    title_name = SHORT.get(f["slug"], title_name)
    free_word = " Free" if f["cost"] == "Free" else ""
    title = f'{title_name}: How to Fill{free_word}, When & Official Site'
    if len(title) > 62: title = f'{title_name}: When, Cost & Official Site'
    if len(title) > 62: title = f'{title_name} — Official Site & Window'
    window_short = f["window_text"].split(",")[0].split(" — ")[0].lower()
    desc = (f'How to fill the {title_name}{free_word.lower()}: who must file, when to file '
            f'({window_short}), official cost and the one official site.')
    if len(desc) > 165:
        desc = (f'{title_name}: who must file, when the window opens, official cost ({cost_short(f).lower()}) '
                f'and the one official site — {f["official_label"]}.')
    others_heading = f'More forms in {f["region"]}' if any(o["region"] == f["region"] and o["slug"] != f["slug"] for o in FORMS) else "More arrival forms"
    official_box = (f'<p><strong>File only here:</strong> <a href="{f["official"]}" target="_blank" rel="noopener">{f["official_label"]}</a> — run by {f["operator"]}. The Digital Agency\'s official information page is at services.digital.go.jp/en/visit-japan-web/.</p>'
                    if f["slug"] == "japan-visit-japan-web" else
                    f'<p><strong>File only here:</strong> <a href="{f["official"]}" target="_blank" rel="noopener">{f["official_label"]}</a> — run by {f["operator"]}. Every other address is a commercial copy. We link you to the official portal — we are not the government and never ask for your passport or payment.</p>')
    body = f"""{header("/forms/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/forms/">All forms</a> / {f["name"]}</p>
  <h1>{f["full"]} — {f["country"]}</h1>
  <p class="lede">{f["status_line"]}</p>
  <div class="official-box">
    {official_box}
  </div>
{quick_answer(f)}</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table facts">
    <tbody>
      <tr><th>Status</th><td>{f["status"]}</td></tr>
      <tr><th>Filing window</th><td>{f["window_text"]}</td></tr>
      <tr><th>Official cost</th><td>{f["cost"]}</td></tr>
      <tr><th>Since</th><td>{f["since"]}</td></tr>
      <tr><th>Run by</th><td>{f["operator"]}</td></tr>
    </tbody>
  </table></div>
{weekday_table(f)}{ics_block(f)}  <h2>Who has to file the {f["name"]}?</h2>
  <p>{f["who"]}</p>
  <p>Not sure about your dates? <a href="/#checker">Run the trip checker</a> — it works out your exact filing window from your arrival date.</p>
  <h2>What you need to fill the {f["name"]}</h2>
  <p>{f["need"]}</p>
  <h2>How to fill the {f["name"]} — step by step</h2>
  <ol class="apply-steps">{steps}</ol>
  <h2>Good to know</h2>
  <ul class="notes">{notes}</ul>
  <h2>Questions about the {f["name"]}</h2>
  {faq_html(f["faq"])}
  <p class="src">Source: {f["source"]}. Checked on {f.get("checked", CHECKED)}. General information only, not immigration advice — always confirm on the official site before you travel.</p>
  <p>Next steps: <a href="/tools/when-to-file/?form={f["slug"]}">your exact filing dates</a> · <a href="/tools/scam-checker/">test a site that wants to charge you</a> · <a href="/tools/checklist/">multi-country checklist</a> · <a href="/arrival-card-vs-visa/">arrival card vs visa</a> · <a href="/official-links/">all official arrival card sites</a></p>
  <h2>{others_heading}</h2>
  <div class="sys-grid">{others}</div>
</section>
{AD_BOT}
</main>
{footer()}
"""
    extra = howto_schema(f) + faq_schema(f["faq"]) + web_schema(title, desc, f'/forms/{f["slug"]}/') + crumbs_schema([("Home", "/"), ("All Forms", "/forms/"), (f["name"], f'/forms/{f["slug"]}/')])
    if f.get("open_days", f["window_days"]) is not None:
        extra += forms_data_js() + '<script src="/assets/js/mytrips.js" defer></script>\n' \
            '<script src="/assets/js/trippack.js" defer></script>\n'
    return head(title, desc, f'/forms/{f["slug"]}/', extra) + body


def ics_block(f):
    """Filing-window .ics wiring for form pages WITH a fixed window (Wave C).
    Wiring only: the rule text printed here is the form's own published
    window_text, already shown verbatim in the facts table above; the dates
    are computed in the browser by trippack.js from the same FORMS data and
    the same window maths as the checklist. No facts are added or changed."""
    if f.get("open_days", f["window_days"]) is None:
        return ""
    return f"""  <div class="fp-ics" data-form-slug="{f["slug"]}">
    <h2>Put your {f["name"]} window in your calendar</h2>
    <p>Pick your arrival date and download a small calendar file (.ics) covering the day your filing window opens through your arrival day — set from this rule: {f["window_text"]}.</p>
    <p><label>Your arrival date <input type="date" class="fp-ics-date"></label>
    <button type="button" class="btn fp-ics-btn">Download filing-window calendar (.ics)</button>
    <span class="muted fp-ics-msg" aria-live="polite"></span></p>
    <p class="fp-ics-preview ck-window" aria-live="polite"></p>
  </div>
"""

def page_compare():
    rows = ""
    for f in FORMS:
        rows += (f'<tr><td><a href="/forms/{f["slug"]}/"><strong>{f["name"]}</strong></a></td>'
                 f'<td>{f["country"]}</td><td>{REQ_LABEL[f["req"]]}</td><td>{f["window_text"]}</td>'
                 f'<td>{f["cost"]}</td>'
                 f'<td><a href="{f["official"]}" target="_blank" rel="noopener">{f["official_label"]}</a></td></tr>')
    title = "Arrival Cards Compared: Windows, Costs, Official Sites"
    desc = "Every digital arrival form side by side: TDAC, MDAC, SG Arrival Card, All Indonesia, eTravel, India e-Arrival, NZTD — windows, costs, official sites."
    body = f"""{header("/compare/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>All arrival forms, compared</h1>
  <p class="lede">Twenty forms, five different filing-window regimes. This table is the whole family in one place — who must file, when the window opens, what it officially costs (free, with one stated exception), and the one official address.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>Form</th><th>Country</th><th>Status</th><th>Filing window</th><th>Official cost</th><th>File at</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <h2>The three rules that keep you safe</h2>
  <ul class="notes">
    <li><strong>The window is the product.</strong> Most forms open only days before arrival — a site offering to file yours 'weeks ahead, guaranteed' cannot do what it promises.</li>
    <li><strong>Free is the tell.</strong> Every form in this table is free on its official site. Aruba's portal also collects a genuine US$20 sustainability fee — and that is the only official charge anywhere in this table.</li>
    <li><strong>None of them is a visa.</strong> An arrival form never replaces a visa or a travel authorisation your passport needs — it is filed after those, close to the trip.</li>
  </ul>
  <h2>Big destinations with no online arrival form</h2>
  <p>The United States, the United Kingdom and the Schengen area run no traveller-filed arrival form — their systems (ESTA, UK ETA, EES) are authorisations and border records, covered by <a href="https://eta-atlas.pages.dev" target="_blank" rel="noopener">ETA Atlas</a>. Australia still hands out a paper incoming passenger card on the flight. If a site tries to sell you an 'arrival form' for those destinations, close it.</p>
  <p class="muted">Checked on {CHECKED} against official sources.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/compare/", itemlist_schema("Arrival cards compared", [(f['country'] + ' — ' + f['name'], '/forms/' + f['slug'] + '/') for f in FORMS]) + web_schema(title, desc, "/compare/") + crumbs_schema([("Home", "/"), ("Compare", "/compare/")])) + body

def page_changes():
    items = ""
    for date, title_, body_, src in CHANGES:
        items += (f'<article class="change-item"><p class="change-date">{date}</p>'
                  f'<h3>{title_}</h3><p>{body_}</p><p class="src">Source: {src}</p></article>')
    title = "What Changed — Arrival Forms | Arrival Atlas"
    desc = "A dated log of every arrival-form change: India's paper abolition, China's online card, Vietnam's pilot, the TDAC scam warning — each with its source."
    body = f"""{header("/changes/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>What changed</h1>
  <p class="lede">Arrival forms are the fastest-moving paperwork in travel — new systems launch, paper cards are abolished, windows shift. This is the dated, sourced log we keep so the rest of the site never goes quietly stale.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="change-list">{items}</div>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/changes/", web_schema(title, desc, "/changes/") + crumbs_schema([("Home", "/"), ("What changed", "/changes/")])) + body

def page_official_links():
    rows = ""
    for f in FORMS:
        rows += (f'<tr><td><a href="/forms/{f["slug"]}/"><strong>{f["country"]}</strong></a></td>'
                 f'<td>{f["name"]}</td><td>{f["window_text"]}</td><td>{f["cost"]}</td>'
                 f'<td><a class="btn" href="{f["official"]}" target="_blank" rel="noopener">Official site: {f["official_label"]}</a></td></tr>')
    chips = "".join(f'<a class="jump-chip" href="/forms/{f["slug"]}/">{f["country"]}</a>' for f in FORMS)
    title = "Arrival Card Official Sites by Country — Free, No Fee (2026)"
    desc = "Official arrival card sites by country: TDAC, MDAC, Singapore, Cuba, Aruba, Curaçao + 14 more. Free government links and filing windows."
    body = f"""{header("/official-links/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Arrival card official sites, by country</h1>
  <p class="lede">For every arrival card there is exactly one official place to file — free. We link you to the official portal; we are not the government and never ask for your passport or payment.</p>
  <div class="search-box"><label class="search-label" for="site-search">Search your country or form</label><input id="site-search" class="search-input" type="search" placeholder="Try Cuba, Aruba, Curaçao or Brazil" autocomplete="off"><div id="search-results" class="search-results" role="listbox" aria-label="Search results"></div></div>
  <nav class="jump-chips" aria-label="Jump to a country">{chips}</nav>
  <div class="official-box"><p><strong>Travelling to Brazil?</strong> Brazil is not in our 20 arrival-card countries and we found no official Brazil digital arrival card portal (checked 20 December 2026). Don't pay a site selling a 'Brazil arrival card' — check <a href="https://www.gov.br/mre/pt-br/assuntos/portal-consular/vistos/qgrv-simples-ing-07oct26.pdf" target="_blank" rel="noopener">Brazil's official visa table (gov.br, updated 7 October 2026)</a>, and pick your destination above if you're travelling elsewhere.</p></div>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>Country</th><th>Form</th><th>Filing window</th><th>Official cost</th><th>Official site</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <h2>Five signs you are on a copycat site</h2>
  <ul class="notes">
    <li><strong>It asks you to pay for the form.</strong> Every arrival form is free on its official site. (Aruba's US$20 sustainability fee is charged inside the official TRIP Aruba portal only.)</li>
    <li><strong>The address is almost right.</strong> Look-alike domains add words like "online", "apply" or "official" around the real name.</li>
    <li><strong>It promises to file weeks early.</strong> Most windows open 1–7 days before arrival.</li>
    <li><strong>It sells urgency.</strong> Countdown timers and 'express processing' do not exist on the real systems.</li>
    <li><strong>It came from an ad.</strong> Type the official address yourself, or start from this page.</li>
  </ul>
  <p>Guides: <a href="/forms/">all arrival card forms by country</a> · <a href="/which-countries-require-arrival-card/">which countries require an arrival card</a> · <a href="/forgot-arrival-card/">forgot your arrival card?</a></p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    data_js = ("<script>window.FORMS=" + json.dumps(
        [{"slug": f["slug"], "name": f["name"], "country": f["country"],
          "wd": f.get("open_days", f["window_days"]), "req": f["req"], "cost": f["cost"],
          "citizen": f["citizen"], "window_text": f["window_text"],
          "official": f["official"], "official_label": f["official_label"]}
         for f in FORMS]) + ";</script>\n")
    return head(title, desc, "/official-links/", web_schema(title, desc, "/official-links/") + crumbs_schema([("Home", "/"), ("Official links", "/official-links/")]) + data_js + '<script src="/assets/js/search.js" defer></script>\n') + body

def page_trips_index():
    cards = "".join(
        f'<a class="sys-card" href="/trips/{t["slug"]}/">'
        f'<span class="sys-dest">{t["route"]}</span>'
        f'<span class="sys-name">{t["name"]}</span>'
        f'<span class="sys-status">{len(t["stops"])} forms, in filing order</span>'
        f'<span class="sys-go">Plan the forms →</span></a>' for t in TRIPS)
    title = "Multi-Country Arrival Forms — Trip Plans & Windows"
    desc = "Backpacking Southeast Asia? Island-hopping the Caribbean? Each trip plan lists every arrival form on the route, in filing order, with the windows."
    body = f"""{header("/trips/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Trip plans — every form on your route</h1>
  <p class="lede">A single-country trip has one form at most. A multi-country trip has a filing schedule: each form's window is tied to that country's arrival date, so the forms open one by one as you travel. These plans lay out the popular routes in filing order.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="sys-grid">{cards}</div>
  <p class="muted">Travelling a different route? The <a href="/#checker">trip checker</a> covers every destination individually — run it once per country on your itinerary.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/trips/", web_schema(title, desc, "/trips/") + crumbs_schema([("Home", "/"), ("Trip plans", "/trips/")])) + body

def page_trip(t):
    stop_rows = ""
    for i, slug in enumerate(t["stops"], 1):
        f = FRM[slug]
        stop_rows += (f'<tr><td><strong>{i}. {f["country"]}</strong></td>'
                      f'<td><a href="/forms/{f["slug"]}/">{f["name"]}</a></td>'
                      f'<td>{REQ_LABEL[f["req"]]}</td><td>{f["window_text"]}</td><td>{f["cost"]}</td></tr>')
    tips = "".join(f"<li>{x}</li>" for x in t["tips"])
    title = f'{t["name"]} — Arrival Forms | Arrival Atlas'
    if len(title) > 62: title = f'{t["name"].split(":")[0]} Trip — Arrival Forms | Arrival Atlas'
    desc = f'{t["name"]}: every arrival form on this route in filing order — windows, official costs and official sites, plus a free date checker.'
    body = f"""{header("/trips/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/trips/">Trip plans</a> / {t["name"]}</p>
  <h1>{t["name"]}</h1>
  <p class="lede">{t["lede"]}</p>
</section>
{AD_TOP}
<section class="wrap">
  <h2>The forms on this route, in filing order</h2>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>Stop</th><th>Form</th><th>Status</th><th>Filing window</th><th>Cost</th></tr></thead>
    <tbody>{stop_rows}</tbody>
  </table></div>
  <h2>How to work this route</h2>
  <ul class="notes">{tips}</ul>
  <p>Run each stop through the <a href="/#checker">trip checker</a> with that country's arrival date to get its exact window — the day it opens and the day it closes.</p>
  <h2>Questions about this route</h2>
  {faq_html(t["faq"])}
  <p class="src">Windows checked on {CHECKED} against official sources.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    extra = faq_schema(t["faq"]) + web_schema(title, desc, f'/trips/{t["slug"]}/') + crumbs_schema([("Home", "/"), ("Trip plans", "/trips/"), (t["name"], f'/trips/{t["slug"]}/')])
    return head(title, desc, f'/trips/{t["slug"]}/', extra) + body


TOOL_FAQ_SCAM = [
 ("How does the scam-site checker work?", "Paste the address of the site you are looking at. We compare its domain with the 20 official arrival-form addresses published on this site. An exact match (or a page on the official domain) passes. Anything else is flagged with the specific warning signs we found — form-name words in the domain, 'official' or 'apply' padding, or a non-government address. The check runs entirely in your browser; the address you paste is never sent anywhere."),
 ("A site says it is 'official' but your checker flags it. Who is right?", "Arrival forms live on exactly one government address each — they are listed on our official links page. A commercial site can be a legitimate paid agent, but it is never the government, and the form itself is always free on the official address. If a site charges for the form, you do not need it."),
 ("I already paid a copycat site. What now?", "File again on the official site inside your window — a copycat submission may never reach the immigration system. Then contact your card issuer about the charge, and change any password you reused on that site."),
 ("What should an arrival form cost?", "Nothing. Every official arrival form on this site is free. The single exception is Aruba: its form is free, but the official portal also collects a real US$20 sustainability fee from most air arrivals. Any other charge, for any form, is a third party's markup."),
]
TOOL_FAQ_LIST = [
 ("How does the trip checklist builder work?", "Add each country you will arrive in, with its arrival date. The builder works out each form's personal filing window — the day it opens and the day it closes — sorts your forms into the order the windows open, and prints as a clean checklist. It runs entirely in your browser: nothing is stored or sent anywhere, and it never asks for passport details."),
 ("Can one trip really need several arrival forms?", "Yes. Each country runs its own form on its own clock. A Thailand → Malaysia → Singapore → Indonesia loop needs four forms, and because each window is tied to that country's arrival date, they open one by one as you travel — which is exactly what the schedule shows."),
 ("What do I do with the printed checklist?", "Tick each form off as you file it inside its window, and keep the printout with your travel documents. Each row carries the one official address to file on, so you never have to search for it — searching is how travellers land on copycat sites."),
]

def forms_data_js():
    return ("<script>window.FORMS=" + json.dumps(
        [{"slug": f["slug"], "name": f["name"], "country": f["country"],
          "wd": f.get("open_days", f["window_days"]), "req": f["req"], "cost": f["cost"],
          "citizen": f["citizen"], "window_text": f["window_text"],
          "official": f["official"], "official_label": f["official_label"]}
         for f in FORMS]) + ";</script>\n")

def page_tools():
    title = "Free Arrival Card Tools — Scam & Window Checker"
    desc = "Free arrival-card tools: when-to-file calculator, scam-site checker against the official addresses, and a printable multi-country filing checklist."
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Free tools for arrival forms</h1>
  <p class="lede">Three tools, all free, all running entirely in your browser — nothing you enter is stored or sent anywhere, and none of them asks for passport details.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="tool-grid">
    <a class="tool-card" href="/tools/scam-checker/"><span class="tool-tag">Scam shield</span><h3>Is this site a scam?</h3><p>Paste any arrival-form website address for a verdict against the 20 official government addresses, plus a price check against the official cost of every form.</p><span class="sys-go">Test a website →</span></a>
    <a class="tool-card" href="/tools/checklist/"><span class="tool-tag">Multi-leg trips</span><h3>Trip checklist builder</h3><p>Add up to 6 stops with arrival dates and get one filing schedule — every form and its exact window, in the order the windows open — ready to print.</p><span class="sys-go">Build my checklist →</span></a>
  </div>
  <p class="muted">Looking for one country's form instead? The <a href="/#checker">trip checker</a> covers a single destination, and <a href="/compare/">compare</a> shows all twenty forms side by side. Planning ahead? <a href="/#my-trips">My trips</a> saves a destination and arrival date on this device only, with its own filing checklist.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/tools/", web_schema(title, desc, "/tools/") + crumbs_schema([("Home", "/"), ("Tools", "/tools/")])) + body

def page_scam_checker():
    title = "Is This Arrival Form Site a Scam? | Arrival Atlas"
    desc = "Paste any TDAC, MDAC or arrival-form website address: instant verdict against the 20 official government addresses, plus a price check. Free, in-browser."
    opts = "".join(f'<option value="{f["slug"]}">{f["country"]} — {f["name"]} (official: {f["cost"]})</option>' for f in FORMS)
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/tools/">Tools</a> / Scam-site checker</p>
  <h1>Is this arrival-form site a scam?</h1>
  <p class="lede">In March 2026 Thai Immigration said at least 10% of foreign arrivals had registered through fraudulent TDAC websites — sites that copy the free form and add a charge (one large commercial service charges US$69.99 for the TDAC alone). Paste the address of the site in front of you: we compare it with the 20 official government addresses and tell you plainly.</p>
</section>
<section class="wrap tool-panel">
  <h2>1 · Test the website address</h2>
  <label class="tool-label">Website address (URL)
    <input type="text" id="sc-url" placeholder="e.g. https://tdac.immigration.go.th" autocomplete="off" spellcheck="false"></label>
  <p><button class="btn" id="sc-go" type="button">Test this address</button></p>
  <div id="sc-result" aria-live="polite"></div>
  <h2>2 · Test the price you were quoted</h2>
  <div class="checker-grid">
    <label class="tool-label">Which form?
      <select id="pc-form">{opts}</select></label>
    <label class="tool-label">Price quoted (US$)
      <input type="number" id="pc-price" min="0" step="0.01" placeholder="0"></label>
  </div>
  <p><button class="btn" id="pc-go" type="button">Check this price</button></p>
  <div id="pc-result" aria-live="polite"></div>
  <p class="muted">Both checks run entirely in your browser — the address and price you enter are never stored or sent anywhere. The official addresses and costs are the ones published on our <a href="/official-links/">official links</a> page, checked on {CHECKED}.</p>
</section>
{AD_TOP}
<section class="wrap">
  <h2>Questions about arrival-form scams</h2>
  {faq_html(TOOL_FAQ_SCAM)}
</section>
{AD_RES}
{AD_BOT}
</main>
{footer()}
"""
    extra = webapp_schema("Arrival Form Scam-Site Checker", desc, "/tools/scam-checker/") + faq_schema(TOOL_FAQ_SCAM) + web_schema(title, desc, "/tools/scam-checker/") + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("Scam Checker", "/tools/scam-checker/")]) + forms_data_js() + '<script src="/assets/js/tools.js" defer></script>\n'
    return head(title, desc, "/tools/scam-checker/", extra) + body

def page_checklist():
    title = "Arrival Form Checklist Builder — Multi-Country, Free"
    desc = "Add up to 6 stops with arrival dates: one printable filing schedule with every arrival form's exact window, in the order the windows open. Free."
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/tools/">Tools</a> / Trip checklist</p>
  <h1>Trip checklist builder</h1>
  <p class="lede">One country, one form. Several countries — a filing schedule. Add each stop on your trip with its arrival date and we work out every form's window, sort them into the order the windows open, and lay it out ready to print and tick off.</p>
</section>
<section class="wrap tool-panel no-print">
  <div id="cl-legs"></div>
  <p><button class="btn" id="cl-add" type="button">+ Add another stop</button>
  <button class="btn btn-alt" id="cl-build" type="button">Build my checklist</button></p>
  <p class="muted">Up to 6 stops. Runs entirely in your browser — nothing is stored or sent anywhere, and it never asks for passport details.</p>
</section>
<section class="wrap">
  <div id="cl-result" aria-live="polite"></div>
</section>
{AD_TOP}
<section class="wrap">
  <h2>Questions about multi-country trips</h2>
  {faq_html(TOOL_FAQ_LIST)}
  <p class="src">Windows and costs checked on {CHECKED} against official sources — see each form's page for its named source.</p>
</section>
{AD_RES}
{AD_BOT}
</main>
{footer()}
"""
    extra = webapp_schema("Arrival Form Trip Checklist Builder", desc, "/tools/checklist/") + faq_schema(TOOL_FAQ_LIST) + web_schema(title, desc, "/tools/checklist/") + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("Trip Checklist", "/tools/checklist/")]) + forms_data_js() + '<script src="/assets/js/tools.js" defer></script>\n'
    return head(title, desc, "/tools/checklist/", extra) + body


WHEN_FAQ = [
 ("How many days before arrival can I submit an arrival card?",
  "It depends on the country, and the window is short: most of the 20 forms on this site open 1 to 7 days before you land, and three (Japan, China, Dominican Republic) have no fixed window. Filing earlier than the window is not possible — the official form will not accept your arrival date yet. Pick your form and landing date above and the calculator gives your exact first filing day."),
 ("Do I count back from the day I leave home or the day I land?",
  "The day you land in the destination. On an overnight flight you land the day after you leave, and counting from departure makes you file a day too early. Every date this calculator gives is counted back from your arrival date in the destination."),
 ("What if my window is already open?",
  "File now, on the official site linked in your result. Most windows stay open until arrival day, but leaving it to the airport means queues, kiosks and copycat sites found in a panic search. The official form is free (Aruba's US$20 sustainability fee is the one stated exception)."),
 ("Can I file weeks ahead to be safe?",
  "For most arrival cards, no — and anyone selling 'file weeks ahead, guaranteed' cannot do what they promise, because the official system itself will not take the submission yet. What you can do weeks ahead is set the reminder: download the calendar file above for the morning your window opens."),
]

def page_when_to_file():
    rows = ""
    for f in FORMS:
        wd = f.get("open_days", f["window_days"])
        opens = f'{wd} day{"s" if wd != 1 else ""} before landing' if wd is not None else "No fixed window"
        rows += (f'<tr><td><a href="/forms/{f["slug"]}/"><strong>{f["country"]} — {f["name"]}</strong></a></td>'
                 f'<td>{opens}</td><td>{f["window_text"]}</td><td>{cost_short(f)}</td></tr>')
    title = "When to File Your Arrival Card — Free Date Calculator"
    desc = "How many days before arrival can you submit the TDAC, MDAC, SG Arrival Card or any arrival card? Pick your form and landing date for your exact window."
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/tools/">Tools</a> / When to file</p>
  <h1>When can I file my arrival card?</h1>
  <p class="lede">Arrival cards cannot be filed weeks ahead — each country opens a short window, usually 1 to 7 days before you land, and the official form rejects earlier submissions. Pick your form and the day you <strong>land</strong> (not the day you leave home): we give the exact day your window opens, whether it is open now, and a calendar file for that morning.</p>
</section>
<section class="wrap tool-panel">
  <h2>Work out your filing dates</h2>
  <div class="checker-grid">
    <label class="tool-label">Which arrival form?
      <select id="wf-form"></select></label>
    <label class="tool-label">Day you land in the destination
      <input type="date" id="wf-date"></label>
  </div>
  <label class="ck-check"><input type="checkbox" id="wf-citizen"> <span id="wf-citizen-label">I am a citizen of the destination country</span></label>
  <div id="wf-result" aria-live="polite"></div>
  <p class="mt-save-row no-print"><button type="button" class="btn" id="wf-ics">Download calendar reminder (.ics)</button>
  <button type="button" class="btn btn-alt" id="wf-copy">Copy my filing summary</button>
  <span id="wf-msg" class="muted" aria-live="polite"></span></p>
  <p class="muted">Runs entirely in your browser — nothing is stored or sent anywhere, and it never asks for passport details. Dates are counted from the same verified window rules as each form guide, checked on {CHECKED}. General information only: confirm on the official site before you travel.</p>
</section>
{AD_RES}
<section class="wrap">
  <h2>Every arrival card, and how early it opens</h2>
  <p>One table for the question travellers ask most. “Opens” is counted back from your landing day; where a government states its window in hours (72, 96 or 24), your arrival time matters as well as the date.</p>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>Form</th><th>Window opens</th><th>Official rule</th><th>Official cost</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <h2>Questions about filing windows</h2>
  {faq_html(WHEN_FAQ)}
  <p>Going to more than one country? The <a href="/tools/checklist/">trip checklist builder</a> schedules every stop in the order the windows open. Worried a site wants to charge you? <a href="/tools/scam-checker/">Test it against the official addresses</a>.</p>
  <p class="src">Window rules checked on {CHECKED} against official sources — each form guide names its source.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    extra = webapp_schema("Arrival Card Filing-Window Calculator", desc, "/tools/when-to-file/") + faq_schema(WHEN_FAQ) + web_schema(title, desc, "/tools/when-to-file/") + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("When to File", "/tools/when-to-file/")]) + forms_data_js() + '<script src="/assets/js/mytrips.js" defer></script>\n' + '<script src="/assets/js/trippack.js" defer></script>\n' + '<script src="/assets/js/when.js" defer></script>\n'
    return head(title, desc, "/tools/when-to-file/", extra) + body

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

def page_vs_visa():
    title = "Arrival Card vs Visa vs ETA — What Is the Difference?"
    desc = "Is the TDAC a visa? No. Arrival card, visa and ETA explained: what each document does, when you apply, what it costs, and which order to sort them in."
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Arrival card vs visa</p>
  <h1>Arrival card vs visa vs ETA</h1>
  <p class="lede">Three documents, three different jobs, three different clocks — and copycat sites profit from blurring them. An <strong>arrival card</strong> is a free declaration filed days before you land. A <strong>visa</strong> is permission to travel to the border. An <strong>ETA</strong> is a lighter pre-travel authorisation for visa-exempt passports. None of them replaces another.</p>
</section>
{AD_TOP}
<section class="wrap">
  <h2>The three documents side by side</h2>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th></th><th>Arrival card</th><th>Visa</th><th>ETA / travel authorisation</th></tr></thead>
    <tbody>
      <tr><th>What it does</th><td>Declares your arrival: identity, flight, address in the country</td><td>Grants permission to travel to the border and ask to enter</td><td>Pre-screens visa-exempt travellers before they board</td></tr>
      <tr><th>When you apply</th><td>Inside a short window — usually 1 to 7 days before landing</td><td>Weeks or months ahead; processing time varies</td><td>Days to weeks ahead; often valid for repeated trips</td></tr>
      <tr><th>Official cost</th><td>Free for 19 of the 20 forms here (Aruba adds a US$20 sustainability fee)</td><td>Set by each government; usually a real fee</td><td>Usually a small official fee</td></tr>
      <tr><th>One per…</th><td>Arrival — file again for every entry</td><td>Validity period on the visa</td><td>Passport, while it stays valid</td></tr>
      <tr><th>Examples</th><td><a href="/forms/thailand-tdac/">Thailand TDAC</a>, <a href="/forms/malaysia-mdac/">Malaysia MDAC</a>, <a href="/forms/singapore-sgac/">SG Arrival Card</a>, <a href="/forms/india-e-arrival/">India e-Arrival</a></td><td>Embassy or official e-visa systems</td><td>ESTA, UK ETA, ETIAS — covered by <a href="https://eta-atlas.pages.dev" target="_blank" rel="noopener">ETA Atlas</a></td></tr>
    </tbody>
  </table></div>
  <h2>Which ones does your trip need?</h2>
  <ol class="apply-steps">
    <li><strong>Check the visa question first.</strong> It depends on your passport and destination, and it has the longest clock. An arrival card never substitutes for a visa you need.</li>
    <li><strong>Then check for a travel authorisation.</strong> The United States, the United Kingdom and the Schengen area run authorisations and border records rather than traveller-filed arrival cards — see <a href="https://eta-atlas.pages.dev" target="_blank" rel="noopener">ETA Atlas</a> for those systems.</li>
    <li><strong>File the arrival card last, inside its window.</strong> Pick your destination in the <a href="/#checker">trip checker</a>, or get your exact first filing day from the <a href="/tools/when-to-file/">when-to-file calculator</a> — most forms cannot be submitted earlier, however organised you are.</li>
    <li><strong>Pay nobody for the arrival card.</strong> If a website charges for a TDAC, MDAC or SG Arrival Card, it is not the government. <a href="/tools/scam-checker/">Test the address</a> before you trust it.</li>
  </ol>
  <h2>Questions travellers ask</h2>
  {faq_html(VS_FAQ)}
  <p class="src">General information only, not immigration advice. Arrival-form facts checked on {CHECKED} against official sources; visa and authorisation rules depend on your passport — confirm on the destination's official site before you travel.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    extra = faq_schema(VS_FAQ) + web_schema(title, desc, "/arrival-card-vs-visa/") + crumbs_schema([("Home", "/"), ("Arrival Card vs Visa", "/arrival-card-vs-visa/")])
    return head(title, desc, "/arrival-card-vs-visa/", extra) + body


# ---------------------------------------------------------------- forgot / transit (slot 20, 15 Dec 2026)
# Fallback tiers are taken ONLY from each form's own status/notes above — no invented
# airport promises. "none-stated" = our verified guide records no paper/kiosk fallback.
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
}
FORGOT_DEFAULT = ("none-stated", "Our verified guide records no paper or kiosk fallback for this form — treat filing inside the window, before check-in, as required. Airlines may ask for the confirmation at check-in.")

# Countries covered on this page before their full guide exists (22 Dec 2026: Jamaica,
# added ahead of the first Quora answer linking here — facts from the prepared answer:
# official enterjamaica.gov.jm, free, 30-day window, paper replaced Sep 2023).
FORGOT_EXTRA = [
 dict(slug="jamaica-c5", country="Jamaica", name="C5 — online immigration + customs declaration",
      window="Up to 30 days before arrival", status="Required — paper card replaced September 2023",
      official="https://enterjamaica.gov.jm", official_label="enterjamaica.gov.jm",
      tier="none-stated",
      fallback="File free only at enterjamaica.gov.jm, up to 30 days before arrival. If you forgot, file immediately before check-in and save the confirmation on your phone; a site charging you to file it is not the government."),
]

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

def page_forgot():
    title = "Forgot Your Arrival Card? What Happens + Fix by Country"
    desc = "Forgot the TDAC, MDAC or SG Arrival Card? What happens, paper and kiosk fallbacks by country, and the transit rule — free official links."
    options = "".join(f'<option value="{f["slug"]}">{f["country"]} — {f["name"]}</option>' for f in FORMS)
    options += "".join(f'<option value="{f["slug"]}">{f["country"]} — {f["name"]}</option>' for f in FORGOT_EXTRA)
    data = {f["slug"]: {"country": f["country"], "name": f["name"], "window": f["window_text"],
            "status": f["status"], "official": f["official"], "official_label": f["official_label"],
            "tier": FORGOT_TIER.get(f["slug"], FORGOT_DEFAULT)[0], "guide": True,
            "fallback": FORGOT_TIER.get(f["slug"], FORGOT_DEFAULT)[1]} for f in FORMS}
    for f in FORGOT_EXTRA:
        data[f["slug"]] = {"country": f["country"], "name": f["name"], "window": f["window"],
            "status": f["status"], "official": f["official"], "official_label": f["official_label"],
            "tier": f["tier"], "guide": False, "fallback": f["fallback"]}
    rows = "".join(
        f'<tr><th><a href="/forms/{f["slug"]}/">{f["country"]}</a></th><td>{f["name"]}</td>'
        f'<td>{f["status"]}</td><td>{FORGOT_TIER.get(f["slug"], FORGOT_DEFAULT)[1]}</td></tr>' for f in FORMS)
    rows += "".join(
        f'<tr><th>{f["country"]}</th><td>{f["name"]}</td>'
        f'<td>{f["status"]}</td><td>{f["fallback"]}</td></tr>' for f in FORGOT_EXTRA)
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Forgot your arrival card?</p>
  <h1>Forgot your arrival card? What happens — and the fix</h1>
  <p class="lede"><strong>Answer in 10 seconds:</strong> file it now on the official site if your window is open — most windows include arrival day, so same-day filing normally still counts. If you have already landed, a few countries still have paper or airport kiosks (South Korea, Japan, China, New Zealand, Thailand, Cambodia, Barbados); where paper was abolished with no stated fallback, expect to be held at check-in or immigration until it is filed. Transit passengers who stay airside usually need nothing.</p>
</section>
{AD_TOP}
<section class="wrap" aria-labelledby="picker-h">
  <h2 id="picker-h">Your situation, your country — instant verdict</h2>
  <div class="quick-answer">
    <p class="qa-title">Free · No sign-up · Runs on your device · Official links only</p>
    <label for="fg-country">Destination</label>
    <select id="fg-country">{options}</select>
    <label for="fg-situation">Your situation</label>
    <select id="fg-situation">
      <option value="before">I forgot — flight is today / I have not boarded yet</option>
      <option value="landed">I have already landed without filing</option>
      <option value="transit-airside">I am only transiting (staying airside, no immigration)</option>
      <option value="transit-enter">My transit clears immigration (bags, hotel, self-transfer)</option>
      <option value="mistake">I filed, but with a mistake</option>
    </select>
    <div id="fg-result" role="status" aria-live="polite"></div>
    <p class="qa-foot"><button type="button" class="btn" id="fg-copy">Copy this verdict</button>
    <span class="muted">Your pick is saved on this device only.</span></p>
  </div>
  <script>window.FORGOT={json.dumps(data)};</script>
  <script>
  (function(){{var c=document.getElementById('fg-country'),s=document.getElementById('fg-situation'),r=document.getElementById('fg-result');
  try{{var saved=JSON.parse(localStorage.getItem('aa-forgot')||'null');if(saved){{c.value=saved.c;s.value=saved.s;}}}}catch(e){{}}
  function verdict(){{var d=window.FORGOT[c.value];if(!d)return;var v='';
    if(s.value==='transit-airside')v='Usually no card needed: staying in the international transit area without passing immigration is exempt in most systems, including Singapore and Thailand. If your booking forces you to collect bags or check in again, you are not airside transit — pick the next option.';
    else if(s.value==='transit-enter')v='You are an arrival, so the '+d.name+' applies. File it inside its window ('+d.window.toLowerCase()+') on the official site before you travel.';
    else if(s.value==='mistake')v='Check the official site for an update option first (Thailand TDAC allows updating most fields). Where a field cannot be changed, submit a fresh correct form so the latest valid submission is used, and tell the officer on arrival.';
    else if(s.value==='before')v='File now on the official site — window: '+d.window+'. Most windows include arrival day, so same-day filing normally still counts. Save the confirmation before check-in; airlines may ask for it. '+d.fallback;
    else v=d.fallback+' Go to the official site or the airport help/kiosk point before immigration, and expect delay.';
    r.innerHTML='<p><strong>'+d.country+' — '+d.name+'.</strong> '+v+'</p><p>Official site (free): <a href="'+d.official+'" target="_blank" rel="noopener">'+d.official_label+'</a>'+(d.guide?' · <a href="/forms/'+c.value+'/">Full '+d.country+' guide</a> · <a href="/tools/when-to-file/?form='+c.value+'">Your exact filing dates</a>':'')+'</p>';
    try{{localStorage.setItem('aa-forgot',JSON.stringify({{c:c.value,s:s.value}}));}}catch(e){{}}}}
  c.addEventListener('change',verdict);s.addEventListener('change',verdict);verdict();
  document.getElementById('fg-copy').addEventListener('click',function(){{if(navigator.clipboard)navigator.clipboard.writeText(r.textContent.trim());this.textContent='Copied';}});}})();
  </script>
</section>
<section class="wrap">
  <h2>Honest comparison: how bad is forgetting, by country?</h2>
  <p>Three real tiers, from each form's own verified status — we do not promise a kiosk where our guide records none.</p>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>Country</th><th>Form</th><th>Status</th><th>If you forget</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <h2>Questions travellers ask</h2>
  {faq_html(FORGOT_FAQ)}
  <p>Still planning, not panicking? <a href="/which-countries-require-arrival-card/">Which countries require an arrival card</a> · <a href="/tools/when-to-file/">when-to-file calculator</a> · <a href="/tools/scam-checker/">test a site that wants to charge you</a> · <a href="/arrival-card-vs-visa/">arrival card vs visa</a>.</p>
  <p class="src">General information only, not immigration advice. Fallback tiers come from each destination guide's verified status and notes, checked {CHECKED}; confirm on the official site before you travel.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    extra = faq_schema(FORGOT_FAQ) + web_schema(title, desc, "/forgot-arrival-card/") + crumbs_schema([("Home", "/"), ("Forgot Your Arrival Card", "/forgot-arrival-card/")])
    return head(title, desc, "/forgot-arrival-card/", extra) + body

WHICH_FAQ = [
 ("Which countries require a digital arrival card in 2026?",
  "Twenty in our verified set, including Thailand (TDAC), Malaysia (MDAC), Singapore (SGAC), Indonesia, Philippines, Cambodia, Taiwan, South Korea, Japan, China, India, Vietnam, Maldives, Laos, New Zealand, Cuba, Dominican Republic, Aruba, Curaçao and Barbados."),
 ("Is the digital arrival card free?",
  "Yes, official arrival cards are free (Aruba's form is free but its portal collects a US$20 sustainability fee). Sites charging a processing fee are look-alikes; use official government links."),
 ("How early can I submit the TDAC or MDAC?",
  "Within a short pre-arrival window, commonly 3 days before arrival including the arrival day. Each country guide states its exact window, and the when-to-file checker calculates yours."),
 ("Do transit passengers need an arrival card?",
  "Usually not if staying airside without passing immigration, but exemptions vary by country — check your destination guide's transit note, or the forgot/transit verdict picker."),
 ("What happens if I don't fill the arrival card?",
  "Delay at check-in or the border, possibly being sent to complete it at the airport or refused boarding where airlines check. It takes minutes inside the window — see the forgot-your-arrival-card page for the fallback by country."),
]

def page_which_countries():
    # Regenerated in-generator 15 Dec 2026 (slot 20): this page was hand-built on
    # 11 Dec and absent from main(), so any rebuild orphaned it from the sitemap
    # and its pre-brand head (no og:site_name/og:image/favicon) never updated.
    title = "Which Countries Require a Digital Arrival Card in 2026?"
    desc = "The 20-country master list: Thailand TDAC, Malaysia MDAC, Singapore SGAC and more — free official forms, filing windows, transit and scam warnings."
    rows = "".join(
        f'<tr><th><a href="/forms/{f["slug"]}/">{f["country"]}</a></th><td>{f["name"]}</td>'
        f'<td>{f["window_text"]}</td><td>{f["status"]}</td>'
        f'<td><a href="/forms/{f["slug"]}/">Official form guide</a></td></tr>' for f in FORMS)
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Which countries require an arrival card?</p>
  <h1>Which countries require a digital arrival card in 2026?</h1>
  <p class="lede"><strong>Answer in 10 seconds:</strong> twenty countries in our verified set require (or strongly expect) a digital arrival form before or on arrival — Thailand's TDAC, Malaysia's MDAC and Singapore's SGAC are the ones travellers meet most. The official forms are <strong>free</strong>; if a site asks you to pay for an arrival card, it is a look-alike, not the government. Most forms open only a few days before travel, so filing too early fails — each country guide below states its exact window.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>Country</th><th>Form</th><th>Filing window</th><th>Status</th><th>Guide</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <p>Rules change during the year; the <a href="/changes/">changes log</a> tracks what moved, and every guide links the official government site so you can confirm before you fly. This page is a map, not a substitute for the official rules for your nationality and route.</p>
  <h2>Do I need to fill a digital arrival card before my flight?</h2>
  <p>If your destination is in the table, yes — complete it inside its window before departure, because airlines may check it at check-in and border officers will ask for the confirmation. An arrival card is not a visa: it is the digital replacement for the paper landing card, and needing one says nothing about whether you also need a visa. <a href="/arrival-card-vs-visa/">Arrival card vs visa</a> untangles the two. Forgot yours? See <a href="/forgot-arrival-card/">what happens if you don't fill it in, by country</a>.</p>
  <h2>How early can I submit the Thailand TDAC or Malaysia MDAC?</h2>
  <p>Both work on a short pre-arrival window — within 3 days before arrival including the arrival day — and submitting earlier than the window simply will not go through. The <a href="/tools/when-to-file/">when-to-file checker</a> works out your earliest filing moment from your flight date.</p>
  <h2>Is the arrival card free, or do I have to pay?</h2>
  <p>The official arrival cards are free. Paid sites imitate the official names and charge a "processing fee" for a form you could file yourself in minutes. Use the <a href="/official-links/">official links list</a> and the <a href="/tools/scam-checker/">scam checker</a> before entering passport details anywhere.</p>
  <h2>What happens if I don't fill the arrival card?</h2>
  <p>Expect delay: being sent to complete it at the airport, missing a connection, or in the worst case being refused boarding by an airline that checks documents before departure. The <a href="/forgot-arrival-card/">forgot-your-arrival-card page</a> gives the paper/kiosk fallback for each country.</p>
  <h2>Do transit passengers need an arrival card?</h2>
  <p>Usually not if you stay airside and do not pass immigration — but exemptions are country-specific, and some forms still apply to transit travellers who change terminals or self-transfer. Check the transit note on your destination's guide before assuming.</p>
  <p class="muted">Free official forms · No sign-up · Official links only — <a href="/compare/">compare all arrival forms</a> · <a href="/tools/checklist/">pre-flight checklist</a> · <a href="/faq/">arrival card FAQ</a></p>
  <h2>Frequently asked questions</h2>
  {faq_html(WHICH_FAQ)}
</section>
{AD_BOT}
</main>
{footer()}
"""
    extra = faq_schema(WHICH_FAQ) + web_schema(title, desc, "/which-countries-require-arrival-card/") + crumbs_schema([("Home", "/"), ("Which Countries Require an Arrival Card", "/which-countries-require-arrival-card/")])
    return head(title, desc, "/which-countries-require-arrival-card/", extra) + body

def page_pack():
    title = "Your Trip Pack — Printable Checklist | Arrival Atlas"
    desc = "One printable pack per saved trip: destination, arrival date, filing-window dates and the tick-off checklist, from the same verified facts as My trips."
    body = f"""{header("/#my-trips")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Your trip pack</h1>
  <p class="lede">One printable page for each trip you saved in <a href="/#my-trips">My trips</a>: the destination, your arrival date, the exact filing-window dates, and the same tick-off checklist — assembled on this device, only from your saved trip and the verified facts on that destination's guide page.</p>
  <p class="no-print"><button type="button" class="btn" id="pack-print">Print my trip pack</button></p>
  <p class="muted"><strong>Works offline.</strong> After this page has loaded once, your browser keeps the pack and its checklist available with no connection — your trips never leave this device. Ticking a step here ticks it in My trips too. Always confirm on the official site before you travel.</p>
</section>
<section class="wrap">
  <div id="pack-list"></div>
  <p class="muted" id="pack-empty">No saved trips on this device yet — <a href="/#checker">run the trip checker</a> and tap “Save this trip to My trips”, then come back here for the printable pack.</p>
</section>
</main>
{footer(smartlink="", ads=False)}
"""
    extra = web_schema(title, desc, "/pack/") + crumbs_schema([("Home", "/"), ("Trip Pack", "/pack/")]) + forms_data_js() + \
        '<script src="/assets/js/mytrips.js" defer></script>\n' \
        '<script src="/assets/js/trippack.js" defer></script>\n'
    return head(title, desc, "/pack/", extra, robots="noindex, follow") + body

def page_faq():
    title = "Arrival Cards FAQ: Free? When to File? | Arrival Atlas"
    desc = "Answers to the questions travellers ask most: Are arrival cards free? When does the TDAC window open? How do I spot a fake site? Checked 4 December 2026."
    body = f"""{header("/faq/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Frequently asked questions</h1>
  <p class="lede">The questions travellers ask most about the new digital arrival forms — answered in plain words, at official prices.</p>
</section>
{AD_TOP}
<section class="wrap">
  {faq_html(FAQ_PAGE, level=2)}
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/faq/", faq_schema(FAQ_PAGE) + web_schema(title, desc, "/faq/") + crumbs_schema([("Home", "/"), ("FAQ", "/faq/")])) + body

def page_about():
    title = "About Arrival Atlas — What This Site Is (and Is Not)"
    desc = "Arrival Atlas is an independent, free guide to digital arrival forms. We never file forms or charge fees — we show your window and the official site."
    body = f"""{header("/about/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>About Arrival Atlas</h1>
</section>
<section class="wrap">
  <p>Arrival Atlas exists because the last piece of paper in travel is disappearing — unevenly. Country by country, the arrival card you once filled in on the plane is becoming an online form with a filing window of a few days, an official address nobody can remember, and a crowd of copycat sites charging for a form that is free. Thailand measured the problem in March 2026: at least 10% of its foreign arrivals had registered through fraudulent websites.</p>
  <p>This site does one job: for your destination and your arrival date, it tells you <strong>which form you need, when your filing window opens and closes, what it officially costs, and the one official address to file on</strong> — and it keeps a dated log of every launch and change, because this category is still moving.</p>
  <h2>What we are not</h2>
  <ul class="notes">
    <li>Not a government website, and not connected to any government.</li>
    <li>Not a filing service. We never submit forms, hold documents or take payments.</li>
    <li>Not immigration advice. For personal cases, use the official site or a licensed adviser.</li>
  </ul>
  <h2>How we keep it honest</h2>
  <ul class="notes">
    <li>Every fact comes from an official or primary source, named on the page.</li>
    <li>Every page carries the date it was checked. Costs here are the official costs — Aruba's sustainability fee included, middlemen's markups never.</li>
    <li>The <a href="/changes/">change log</a> records each launch, abolition and rollout with its source, so updates are visible, not silent.</li>
  </ul>
  <p>Arrival Atlas is part of a small fleet of free tools, alongside <a href="https://eta-atlas.pages.dev" target="_blank" rel="noopener">ETA Atlas</a> for travel authorisations. It is supported by advertising, which is always labelled.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/about/", web_schema(title, desc, "/about/") + crumbs_schema([("Home", "/"), ("About", "/about/")])) + body

def page_privacy():
    title = "Privacy — Arrival Atlas"
    desc = "Arrival Atlas collects no personal data: the checker runs in your browser, there are no accounts and no filing forms. Advertising slots are labelled."
    body = f"""{header("/privacy/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Privacy</h1>
</section>
<section class="wrap">
  <h2>The short version</h2>
  <p>Arrival Atlas has no accounts, no filing forms and no applications. The trip checker runs entirely in your browser — the destination and date you pick are never stored or sent anywhere, and the site never asks for passport details.</p>
  <h2>What we do not collect</h2>
  <ul class="notes">
    <li>No names, passport numbers, dates of birth or travel documents — the site never asks for them.</li>
    <li>No sign-ups, no newsletters, no contact forms.</li>
  </ul>
  <h2>Saved trips, trip packs and offline use</h2>
  <p>If you save a trip in My trips, the destination, arrival date and your ticked steps are stored only in this browser's local storage, on this device — never sent to us or anyone else, and deleting your browser data deletes them. The printable trip pack is assembled from that stored trip on this device. To make the pack open with no connection, the site stores its own pages and scripts in your browser's cache (a service worker); that cache holds only the site's own files, never your trip details, which stay in local storage as above. Calendar (.ics) files are generated in your browser and downloaded by you — nothing about them is sent anywhere.</p>
  <h2>Advertising</h2>
  <p>The site is supported by advertising. Ad slots are labelled "Advertisement" and are served by Adsterra, our advertising partner; Adsterra may use cookies to measure and personalise ads, as described in its own privacy policy. We also use Google Analytics (GA4) for anonymous, aggregated visit statistics — pages visited, approximate country, and device type — so we can see which guides are used; Google Analytics uses cookies for this. We never sell — or even hold — personal data.</p>
  <h2>Links to official sites</h2>
  <p>When you follow a link to a government site, that site's own privacy policy applies — and the form there will ask for your travel details, as official forms do. Always check the address bar: you should be on the official domain listed on our <a href="/official-links/">official links</a> page.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/privacy/", web_schema(title, desc, "/privacy/") + crumbs_schema([("Home", "/"), ("Privacy", "/privacy/")])) + body

def page_404():
    title = "Page not found — Arrival Atlas"
    desc = "That page does not exist. Check which arrival form you need from the Arrival Atlas home page."
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>That page landed somewhere else</h1>
  <p class="lede">The page you asked for does not exist. Start again from the <a href="/">checker</a>, browse <a href="/forms/">all twenty forms</a>, or plan a route in <a href="/trips/">trip plans</a>.</p>
</section>
</main>
{footer(smartlink="", ads=False)}
"""
    return head(title, desc, "/404.html", robots="noindex, nofollow", canonical=False) + body

# ---------------------------------------------------------------- main
# --- Ads fix 16 Dec 2026 (batch B): placement postprocessor, applied
# to every generated page so rebuilds keep Native near result/FAQ,
# leaderboard below hero, 300x250 at end. See assets/js/ads.js.
def fix_ads_html(html, site):
    import re as _re
    # cache-bust loader + stylesheet so the fix reaches returning visitors
    html = _re.sub(r'ads\.js(\?v=[^"\']*)?', 'ads.js?v=adsfix16', html)
    html = _re.sub(r'style\.css(\?v=[^"\']*)?', 'style.css?v=trip20dec', html)
    if 'ad-slot' not in html:
        return html
    NATIVE = '<div class="ad-slot native-slot" data-slot="native"></div>'
    LEADER = '<div class="ad-slot leader-slot" data-slot="page-top"></div>'
    BOTTOM = '<div class="ad-slot" data-slot="page-bottom"></div>'
    if site == 'arrival-atlas':
        BOTTOM = '<div class="ad-slot wrap" data-slot="page-bottom"></div>'
        LEADER = '<div class="ad-slot wrap leader-slot" data-slot="page-top"></div>'
    if site == 'eta-atlas':
        BOTTOM = '<div class="ad-slot wrap" data-slot="page-bottom"></div>'
        LEADER = '<div class="ad-slot wrap leader-slot" data-slot="page-top"></div>'
    if site == 'citizenship-atlas':
        BOTTOM = '<div class="ad-slot bottom-slot" data-slot="page-bottom"></div>'

    def slot_div(name):
        m = _re.search(r'<div[^>]*data-slot="' + name + r'"[^>]*></div>', html)
        return m

    def section_start_before(pos):
        """Start of the <section> enclosing position pos, if it opens nearby."""
        s = html.rfind('<section', 0, pos)
        if s >= 0 and pos - s < 400 and '</section>' not in html[s:pos]:
            return s
        return pos

    def insert_at(pos, snippet):
        nonlocal html
        html = html[:pos] + snippet + '\n' + html[pos:]

    # --- DraftMint: Native (tool-bottom) was buried after Other-tools/FAQ.
    # Move it directly below the tool card (before the guide section).
    if site == 'draftmint':
        m = slot_div('tool-bottom')
        g0 = html.find('<section class="guide">')
        if m and 'native-slot' in m.group(0):
            return html  # already moved (idempotent)
        if m:
            div = m.group(0).replace('class="ad-slot"', 'class="ad-slot native-slot"')
            html = html[:m.start()] + html[m.end():]
            g = html.find('<section class="guide">')
            if g < 0:
                g = html.find('<section class="content-sec">')
            if g < 0:  # about/privacy: after the first content card
                c = html.find('<div class="card"')
                if c >= 0:
                    depth, i = 0, c
                    for mm in _re.finditer(r'<div\b|</div>', html[c:]):
                        depth += 1 if mm.group(0) == '<div' else -1
                        if depth == 0:
                            i = c + mm.end(); break
                    g = i
            if g < 0:
                g = m.start()  # keep original spot rather than drop it
            insert_at(g, div)
        # leader stacked directly on the 300: move leader mid-page
        lm = slot_div('leader'); bm = slot_div('page-bottom')
        if lm and bm and abs(lm.start() - bm.start()) < 200:
            div = lm.group(0)
            html = html[:lm.start()] + html[lm.end():]
            anchor = _re.search(r'<h2[^>]*>[^<]*(?:Other tools|Questions people ask)', html)
            if anchor:
                insert_at(section_start_before(anchor.start()), div)
            else:
                cards = [mm.start() for mm in _re.finditer(r'<div class="card"', html)]
                insert_at(cards[-1] if cards else slot_div('page-bottom').start(), div)
        return html

    # --- Wire sites: leaderboard sat above the hero (before <main>).
    # Move it below the hero / page-head, or below the article title block.
    if site in ('travel-rules-wire', 'anime-watch-order-wire'):
        m = slot_div('page-top')
        if m and m.start() < html.find('<main'):
            div = m.group(0)
            html = html[:m.start()] + html[m.end():]
            hero = _re.search(r'<section[^>]*class="[^"]*(?:hero|page-head)[^"]*"[^>]*>', html)
            if hero:
                depth, end = 0, hero.end()
                for mm in _re.finditer(r'<section\b|</section>', html[hero.start():]):
                    depth += 1 if mm.group(0) == '<section' else -1
                    if depth == 0:
                        end = hero.start() + mm.end(); break
                insert_at(end, div)
            else:
                h2 = html.find('<h2')
                if h2 >= 0:
                    insert_at(h2, div)

    # --- Convert an existing mid-page 300 slot into the Native slot where it
    # already sits next to the result/tool (no extra ad added).
    converted = False
    for mid in ('below-programmes', 'below-checker'):
        m = slot_div(mid)
        if m:
            html = html[:m.start()] + NATIVE + html[m.end():]
            converted = True

    # --- Arrival: results 300 stacked directly on page-bottom 300: drop the
    # duplicate end slot (the 300 stays at the results screen).
    if site == 'arrival-atlas':
        html = _re.sub(r'(<div[^>]*data-slot="results"[^>]*></div>)\s*<div[^>]*data-slot="page-bottom"[^>]*></div>',
                       r'\1', html)

    bottom = slot_div('page-bottom')
    native = slot_div('native')

    # --- Native placement: near result/tool, before FAQ; 300 at page end.
    if not native and not converted:
        if bottom:
            bpos = bottom.start()
            faq = _re.search(r'<h2[^>]*>[^<]*(?:[Qq]uestions|FAQ|Frequently asked)', html)
            if faq and faq.start() < bpos:
                insert_at(section_start_before(faq.start()), NATIVE)
            elif faq and faq.start() > bpos:
                # page-bottom already sits before the FAQ: Native takes that
                # spot, the 300 moves to the end (before related/footer).
                html = html[:bpos] + NATIVE + html[bottom.end():]
                anchor = _re.search(r'<h2[^>]*>[^<]*(?:Related sites|All our websites|Other countries|Other programmes|More by|More from)', html[faq.start():])
                f = html.find('<footer')
                if anchor and (f < 0 or faq.start() + anchor.start() < f):
                    insert_at(section_start_before(faq.start() + anchor.start()), BOTTOM)
                else:
                    insert_at(f if f >= 0 else len(html), BOTTOM)
            else:
                anchor = _re.search(r'<h2[^>]*>[^<]*(?:More from|More by|Related sites|All our websites|Other countries|Other programmes)', html)
                if anchor and anchor.start() < bpos:
                    insert_at(section_start_before(anchor.start()), NATIVE)
                else:
                    # mid-page section boundary if a clean one exists,
                    # else Native takes the bottom spot and the 300 goes
                    # last (before footer, after related/closing bands)
                    secs = [mm.end() for mm in _re.finditer(r'</section>', html) if mm.end() < bpos]
                    h1 = html.find('</h1>')
                    secs = [s for s in secs if s > h1 and bpos * 0.25 < s < bpos * 0.8
                            and 'ad-slot' not in html[s:s + 120]
                            and 'ad-slot' not in html[max(0, s - 200):s]]
                    arts = [mm.end() for mm in _re.finditer(r'</article>', html) if mm.end() < bpos]
                    if secs:
                        insert_at(min(secs, key=lambda s: abs(s - bpos * 0.5)), NATIVE)
                    elif len(arts) >= 6:
                        # list/grid page: Native mid-grid, 300 stays at end
                        insert_at(arts[len(arts) // 2], NATIVE)
                    else:
                        html = html[:bpos] + NATIVE + html[bottom.end():]
                        f = html.find('<footer')
                        insert_at(f if f >= 0 else len(html), BOTTOM)
        else:
            # no end slot at all: Native before related/footer, 300 last
            anchor = _re.search(r'<h2[^>]*>[^<]*(?:Related sites|All our websites)', html)
            if anchor:
                insert_at(section_start_before(anchor.start()), NATIVE)
            f = html.find('<footer')
            insert_at(f if f >= 0 else len(html), BOTTOM)

    # --- Leaderboard missing (AniMint inner pages etc.): add below hero,
    # i.e. after the first content section. Existing key, desktop only
    # (CSS hides .leader-slot / page-top on phones, loader viewport-gates).
    if not slot_div('page-top') and site != 'draftmint':
        h1 = html.find('</h1>')
        first_slot = html.find('ad-slot')
        secs = [mm.end() for mm in _re.finditer(r'</section>', html)
                if mm.end() > h1 and (first_slot < 0 or mm.end() < first_slot)]
        spot = None
        for s in secs:
            if 'ad-slot' not in html[s:s + 160]:
                spot = s; break
        if spot is not None:
            insert_at(spot, LEADER)
        else:
            # below the hero intro: before the grid / first heading
            art = html.find('<article', h1 if h1 >= 0 else 0)
            h2 = html.find('<h2', h1 if h1 >= 0 else 0)
            spot = art if art >= 0 else h2
            if spot >= 0:
                insert_at(spot, LEADER)
            elif h1 >= 0:
                insert_at(h1 + len('</h1>'), LEADER)
    return html


def write(path, html):
    if isinstance(html, str) and ('ad-slot' in html or 'ads.js' in html):
        html = fix_ads_html(html, 'arrival-atlas')
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    return path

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
    emit("arrival-card-vs-visa/index.html", page_vs_visa(), "/arrival-card-vs-visa/")
    emit("forgot-arrival-card/index.html", page_forgot(), "/forgot-arrival-card/")
    emit("which-countries-require-arrival-card/index.html", page_which_countries(), "/which-countries-require-arrival-card/")
    emit("faq/index.html", page_faq(), "/faq/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("404.html", page_404())
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n' for u in urls if u != "/pack/")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + 404")

if __name__ == "__main__":
    main()
