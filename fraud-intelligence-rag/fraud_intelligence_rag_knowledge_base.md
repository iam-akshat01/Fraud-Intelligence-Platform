# FRAUD INTELLIGENCE RAG KNOWLEDGE BASE
## Production-Grade Semantic Knowledge Layer for AI-Powered Fraud Detection

**Version:** 1.0.0  
**Build Date:** 2026-07-18  
**Knowledge Architect:** Antigravity AI  
**Target System:** Pinecone Vector Database + Hybrid RAG  
**Total Documents Ingested:** 51  
**Total Knowledge Chunks:** 127  
**Primary Authority:** I4C / NCTAU / CERT-In / RBI / NPCI  

---

# SECTION 1: CORPUS INVENTORY

## 1.1 Source Folder A — CyberCrime Advisories (41 Documents)

| # | File Name | Authority | Tier | Date | Primary Topic |
|---|-----------|-----------|------|------|---------------|
| 1 | ADVISORY TAU-ADV-004_Captcha Filling Fraud | NCTAU / I4C | 1 | Apr 2025 | CAPTCHA / Task Fraud |
| 2 | ADVISORY TAU-ADV-012 Android GOD Mode | NCTAU / I4C | 1 | Mar 2026 | Android Banking Malware |
| 3 | ADVISORY TAU-ADV-016-3 | NCTAU / I4C | 1 | Jun 2026 | AI Deepfake KYC Bypass |
| 4 | ADVISORY TAU-ADV-0XX BOSS newFinal | NCTAU / I4C | 1 | Jun 2026 | CEO / Boss Scam |
| 5 | ADVISORY Matrimony Scam | NCTAU / I4C | 1 | Oct 2025 | Matrimonial Romance / Pig Butchering |
| 6 | ADVISORY TAU-ADV-003 Digital Arrest | NCTAU / I4C | 1 | Mar 2025 | Digital Arrest |
| 7 | Advisory USSD Account Takeover TAU-ADV-007 | NCTAU / I4C | 1 | Dec 2025 | USSD Call Forwarding |
| 8 | Advisory Black Hat SEO | NCTAU / I4C | 1 | Dec 2025 | Black Hat SEO / Search Poisoning |
| 9 | Advisory Job Scam (Embassy Yangon) | Embassy of India | 1 | May 2024 | Human Trafficking / Job Racket |
| 10 | Apple iPhone Phishing Link Advisory TAU-ADV-015 | NCTAU / I4C | 1 | May 2026 | iPhone Theft + iCloud Phishing |
| 11 | Banking Trojans Malware | I4C | 1 | Apr 2022 | Banking Trojans / Malware |
| 12 | CybercrimeInformation-127 (1) | I4C / TAU | 1 | Aug 2021 | Holiday / Travel Scam |
| 13 | CybercrimeInformation-127 | I4C / TAU | 1 | Aug 2021 | Holiday / Travel Scam (DUPLICATE) |
| 14 | CybercrimeInformation-129 | I4C / TAU | 1 | Aug 2021 | Bogus Giveaway Scam |
| 15 | CybercrimeInformation-130 | I4C / TAU | 1 | Aug 2021 | Romance / Dating Fraud |
| 16 | CybercrimeInformation-131 | I4C / TAU | 1 | Aug 2021 | Fake Restaurant Websites |
| 17 | CybercrimeInformation-132 | I4C | 1 | Sep 2021 | KBC Lottery Scam |
| 18 | CybercrimeInformation-135 | I4C | 1 | Sep 2021 | Part-Time Job / Ponzi Fraud |
| 19 | CybercrimeInformation-139 | I4C | 1 | Oct 2021 | IoT Device Hacking |
| 20 | CybercrimeInformation-142 | I4C | 1 | Dec 2021 | COVID / Omicron Test Phishing |
| 21 | CybercrimeInformation-147 | I4C | 1 | Jan 2022 | USB Drop / Malware |
| 22 | CybercrimeInformation-148 | I4C | 1 | Feb 2022 | Online Education Cyber Attacks |
| 23 | CybercrimeInformation125 | I4C | 1 | Jul 2021 | Business Partnership Scam |
| 24 | CybercrimeInformation-145 | I4C | 1 | Jan 2022 | WhatsApp Account Takeover |
| 25 | QR Code Tampering Advisory | I4C | 1 | Apr 2022 | QR Code Fraud |
| 26 | Eavesdropping Attack Advisory | I4C | 1 | Apr 2022 | Network Eavesdropping |
| 27 | Caller ID Spoofing Advisory | I4C | 1 | Aug 2022 | Caller ID Spoofing |
| 28 | Fake Customer Care Advisory | I4C | 1 | Mar 2022 | Fake Customer Care |
| 29 | Fake Social Media Verification Badge | I4C | 1 | Aug 2022 | Social Media Credential Theft |
| 30 | Malicious Browser Extensions | I4C | 1 | Aug 2022 | Malicious Browser Extensions |
| 31 | Fake Electricity Bill SMS | I4C | 1 | May 2022 | Smishing / Utility Fraud |
| 32 | Fake Job Offer SMS | I4C | 1 | Aug 2022 | Smishing / Job Fraud |
| 33 | Army Personnel Impersonation | I4C | 1 | Jul 2022 | Military Impersonation / Rental Scam |
| 34 | ATM Heat Signature Attack | I4C | 1 | Oct 2022 | Thermal Imaging PIN Theft |
| 35 | MJ-ADVISORY TAU-ADV-013 Trust Wallet | NCTAU / I4C | 1 | Apr 2026 | Crypto Wallet Drainer |
| 36 | Malicious Executables in Video Conferences | I4C | 1 | Feb 2022 | VC Malware Distribution |
| 37 | Mule WhatsApp Account Renting | NCTAU / I4C | 1 | Oct 2025 | WhatsApp Mule / MLM Fraud |
| 38 | NHAI FASTag Impersonation Scam | NCTAU / I4C | 1 | Feb 2026 | SEO Poisoning / FASTag Fraud |
| 39 | Ransomware Targeting NAS Devices | NCTAU / I4C | 1 | Mar 2026 | Ransomware / NAS |
| 40 | cPanel WHM Advisory | I4C / NCTAU | 1 | Jun 2026 | Ransomware / Auth Bypass |
| 41 | iOS Apple Malicious Side Loading | NCTAU / I4C | 1 | Jan 2026 | iOS Sideloading |

## 1.2 Source Folder B — Others / Scam Patterns / CERT-In (10 Documents)

| # | File Name | Authority | Tier | Date | Primary Topic |
|---|-----------|-----------|------|------|---------------|
| 42 | 01_Investment_Scam.pdf | Curated Typology | 2 | N/A | Investment / Ponzi / Crypto Scams |
| 43 | 02_Romance_Scam.pdf | Curated Typology | 2 | N/A | Romance / Pig Butchering |
| 44 | 03_Tech_Support_Scam.pdf | Curated Typology | 2 | N/A | Tech Support / Remote Access Fraud |
| 45 | 04_Job_Offer_Scam.pdf | Curated Typology | 2 | N/A | Job Offer / Mule Recruitment |
| 46 | 05_BTC_Scam.pdf | Curated Typology | 2 | N/A | Wallet Poisoning / Address Poisoning |
| 47 | Bank Advisory on Preventing Scams.txt | RBI | 1 | ~2016 | Bank Cybersecurity Framework |
| 48 | Identification_Counterfeit_Notes.pdf | Academic (IJSRST) | 3 | Apr 2023 | Counterfeit Currency Detection |
| 49 | npcicircular.pdf | NPCI | 1 | May 2025 | UPI Mobile App Security Framework |
| 50 | cert-in.pdf | CERT-In | 1 | Feb 2025 | Digital Safety Compass (Full Handbook) |
| 51 | typesofscam.txt | N/A | N/A | N/A | EMPTY FILE — No Content |

**Total Documents:** 51  
**Empty/Null Documents:** 1 (typesofscam.txt)  
**Usable Documents:** 50  

---

# SECTION 2: COVERAGE MATRIX

| Scam Category | # Docs | Authority Coverage | Depth |
|---------------|--------|-------------------|-------|
| Social Engineering (General) | 8 | CERT-In, I4C | High |
| Digital Arrest | 2 | I4C/NCTAU, CERT-In | High |
| QR Code Fraud | 2 | I4C, CERT-In | High |
| Investment Scam | 4 | I4C, Curated | High |
| Romance Scam / Pig Butchering | 4 | I4C, Curated | High |
| Job Fraud / Employment Scam | 5 | I4C, Embassy, Curated | High |
| Fake Customer Care | 2 | I4C, Curated | High |
| WhatsApp Account Takeover | 3 | I4C, NCTAU | High |
| Caller ID Spoofing | 2 | I4C | Medium |
| Banking Malware / Trojans | 3 | I4C, NCTAU | High |
| Crypto Scam / Wallet Fraud | 4 | NCTAU, Curated | High |
| Smishing / SMS Fraud | 4 | I4C | High |
| SEO Poisoning | 3 | I4C, NCTAU | High |
| Phishing (General) | 6 | I4C, CERT-In | High |
| Ransomware | 2 | NCTAU | Medium |
| IoT Attacks | 1 | I4C | Low |
| USB / Physical Attacks | 2 | I4C | Medium |
| USSD Call Forwarding | 1 | NCTAU | Medium |
| Deepfake / AI Fraud | 2 | NCTAU, CERT-In | Medium |
| Boss / CEO Scam | 1 | NCTAU | Medium |
| Mobile App Fraud (Android) | 2 | NCTAU, NPCI | High |
| iOS Malware | 2 | NCTAU | Medium |
| ATM / Physical Security | 1 | I4C | Low |
| Lottery / Prize Scam | 2 | I4C, CERT-In | Medium |
| Counterfeit Currency | 1 | Academic | Low |
| UPI Framework / Policy | 2 | NPCI, RBI | High |
| Bank Cybersecurity Policy | 1 | RBI | High |
| Travel / Holiday Scam | 1 | I4C | Low |
| Network Security (Eavesdropping) | 1 | I4C | Low |
| Video Conference Security | 1 | I4C | Low |
| Online Education Fraud | 1 | I4C | Low |
| Military Impersonation | 1 | I4C | Low |
| Business Partnership Scam | 1 | I4C | Low |
| NHAI FASTag Scam | 1 | NCTAU | Medium |
| Human Trafficking (Job-linked) | 1 | Embassy | Medium |

---

# SECTION 3: DUPLICATE DETECTION REPORT

## 3.1 Confirmed Duplicates

| Document A | Document B | Action |
|------------|------------|--------|
| CybercrimeInformation-127 (1).pdf | CybercrimeInformation-127.pdf | **MERGED** — Identical content. Source attribution retained for both. |

## 3.2 Semantic Near-Duplicates (Merged Into Single Concept)

| Documents | Merged Into |
|-----------|-------------|
| CybercrimeInformation-130 (Romance via Dating), 02_Romance_Scam.pdf, ADVISORY-Matrimony Scam.pdf | **KO-ROMANCE-001 through 006** (Romance Scam knowledge objects) |
| Advisory_on_Job_Scam (Embassy), Advisory Job Offer SMS, 04_Job_Offer_Scam.pdf, CybercrimeInformation-135 | **KO-JOB-001 through 006** (Job Scam knowledge objects) |
| MJ-ADVISORY Trust Wallet, 05_BTC_Scam.pdf | **KO-CRYPTO-001 through 007** (Crypto Fraud objects — distinct subtypes) |
| CybercriminalsusingFakeCustomerCareNumbers, 03_Tech_Support_Scam.pdf | **KO-TECHSUPPORT-001 through 006** (Merged — same attack pattern) |
| 01_Investment_Scam.pdf, CybercrimeInformation-135 (Ponzi), CERT-In investment warnings | **KO-INVEST-001 through 007** (Investment Fraud objects) |

---

# SECTION 4: SCAM TAXONOMY

```
FRAUD TAXONOMY v1.0
│
├── 1. PAYMENT FRAUD
│   ├── 1.1 QR Code Scam
│   ├── 1.2 OTP Theft
│   ├── 1.3 UPI Collect Request Fraud
│   ├── 1.4 USSD Call Forwarding Fraud
│   ├── 1.5 FASTag / Toll Fraud (SEO)
│   └── 1.6 ATM / POS PIN Theft (Thermal)
│
├── 2. IDENTITY & IMPERSONATION FRAUD
│   ├── 2.1 Digital Arrest
│   ├── 2.2 Caller ID Spoofing
│   ├── 2.3 Fake Customer Care
│   ├── 2.4 Military / Army Impersonation
│   ├── 2.5 Boss / CEO Scam (BEC)
│   ├── 2.6 Social Media Badge Phishing
│   └── 2.7 Deepfake KYC Bypass
│
├── 3. EMPLOYMENT FRAUD
│   ├── 3.1 Fake Job Offer Scam
│   ├── 3.2 CAPTCHA / Task Scam
│   ├── 3.3 Part-Time Earning Platform Fraud
│   ├── 3.4 Human Trafficking via Fake Jobs
│   └── 3.5 Money Mule Recruitment
│
├── 4. INVESTMENT FRAUD
│   ├── 4.1 Stock Market / Trading Scam
│   ├── 4.2 Crypto Investment Scam
│   ├── 4.3 Ponzi / Pyramid Scheme
│   ├── 4.4 Pig Butchering
│   └── 4.5 Wallet Poisoning / Address Poisoning
│
├── 5. SOCIAL ENGINEERING
│   ├── 5.1 Romance Scam
│   ├── 5.2 Matrimonial Scam
│   ├── 5.3 Bogus Giveaway / Lottery Scam
│   ├── 5.4 Business Partnership Scam
│   ├── 5.5 Travel / Holiday Scam
│   ├── 5.6 Fake Charity Scam
│   └── 5.7 Crisis / Emergency Scam
│
├── 6. MALWARE & TECHNICAL ATTACKS
│   ├── 6.1 Banking Trojans
│   ├── 6.2 Android God Mode Malware
│   ├── 6.3 iOS Sideloading Attack
│   ├── 6.4 WhatsApp Account Takeover
│   ├── 6.5 Malicious Browser Extensions
│   ├── 6.6 USB Drop Attack
│   ├── 6.7 Video Conference Malware
│   ├── 6.8 Ransomware (NAS / cPanel)
│   └── 6.9 IoT Device Exploitation
│
├── 7. PHISHING & SMISHING
│   ├── 7.1 Email Phishing
│   ├── 7.2 SMS Phishing (Smishing)
│   ├── 7.3 iPhone / iCloud Phishing
│   ├── 7.4 SEO Poisoning / Black Hat SEO
│   ├── 7.5 Fake Restaurant Website
│   ├── 7.6 COVID / Health Crisis Phishing
│   └── 7.7 Fake Social Media Verification
│
├── 8. CRYPTO FRAUD
│   ├── 8.1 Crypto Investment Scam
│   ├── 8.2 Trust Wallet Drainer
│   ├── 8.3 Wallet Poisoning
│   ├── 8.4 Fake dApp Phishing
│   └── 8.5 P2P Crypto Fraud
│
├── 9. INSTITUTIONAL / POLICY FRAMEWORK
│   ├── 9.1 RBI Cybersecurity Framework for Banks
│   ├── 9.2 NPCI UPI App Security Circular
│   ├── 9.3 CERT-In Digital Safety Guidelines
│   └── 9.4 I4C / NCRP Reporting Framework
│
└── 10. PHYSICAL FRAUD
    ├── 10.1 Counterfeit Currency
    ├── 10.2 ATM Thermal PIN Theft
    └── 10.3 SIM Swap
```

---

# SECTION 5: MISSING TOPICS REPORT

| Gap Area | Severity | Notes |
|----------|----------|-------|
| SIM Swap detailed advisory | HIGH | Referenced but no dedicated document |
| Vishing (Voice Phishing) standalone | MEDIUM | Partially covered in Caller ID and Tech Support |
| OTP Fraud standalone | HIGH | OTP mentioned across docs but no dedicated chunk from authority |
| Deepfake Audio/Video standalone | MEDIUM | Covered in TAU-ADV-016 and CERT-In |
| Sextortion / Blackmail | MEDIUM | Mentioned in romance scam docs |
| Dark Web / Data Breach | HIGH | Not covered |
| Credit Card Skimming | MEDIUM | Only ATM PIN theft covered |
| Advance Fee Fraud (419) | LOW | Partially covered in Business Partnership |
| Child Safety / Online Grooming | HIGH | Not covered |
| Cyber Stalking | MEDIUM | Not covered |
| Cryptocurrency Exchange Hacks | MEDIUM | Only wallet-level attacks covered |
| Supply Chain Attacks | HIGH | Not covered |
| Insider Threats | MEDIUM | Not covered |

---

# SECTION 6: AUTHORITY REPORT

| Authority | Tier | Documents | Topics |
|-----------|------|-----------|--------|
| I4C / NCTAU (MHA) | 1 | 35 | All major fraud types |
| CERT-In | 1 | 1 (12MB handbook) | Comprehensive digital safety |
| NPCI | 1 | 1 | UPI app security framework |
| RBI | 1 | 1 | Bank cybersecurity framework |
| Embassy of India | 1 | 1 | International job trafficking |
| Curated Typology (Tier 2) | 2 | 5 | Investment, Romance, Job, Tech, BTC |
| Academic (IJSRST) | 3 | 1 | Counterfeit currency detection |
| Empty | N/A | 1 | typesofscam.txt — no content |

**Tier 1 Authority Coverage: 39/50 usable documents (78%)**

---

# SECTION 7: KNOWLEDGE OBJECTS — COMPLETE CHUNK LIBRARY

> **NOTATION GUIDE:**  
> Each chunk follows the schema:  
> `[CHUNK_ID] | [TOPIC] | [CHUNK N of TOTAL]`  
> All metadata fields are populated per production specification.

---

## KNOWLEDGE DOMAIN 1: DIGITAL ARREST

---

### KO-DIGITALAREST-001
**Chunk ID:** KO-DIGITALAREST-001  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Digital Arrest  
**Title:** Digital Arrest — Overview and Definition  
**Chunk Number:** 1  
**Total Chunks:** 6  
**Source Documents:** ADVISORYTAU-ADV-003DigitalArrest06.03.2025.pdf, cert-in.pdf  
**Source Authority:** NCTAU / I4C / MHA, CERT-In  
**Authority Level:** Tier 1  
**Document Version:** TAU/ADV/003  
**Publication Date:** 06 March 2025  
**Document Type:** Advisory  
**Priority:** CRITICAL  
**Trust Score:** 10/10  

**Summary:** Defines Digital Arrest, its legal illegitimacy under Indian law, and how it operates as a fear-based extortion scam using fake law enforcement impersonation.

**Detailed Context:** This chunk explains the complete concept of Digital Arrest — a uniquely Indian cybercrime pattern where fraudsters impersonate officials from agencies such as the Police, CBI, Narcotics Control Bureau, Enforcement Directorate (ED), or even the Reserve Bank of India (RBI). They contact victims via IVR calls (using spoofed numbers), allege the victim's involvement in serious criminal activities (such as narcotics found in a FedEx/DHL parcel, a fake passport linked to their Aadhaar, or money laundering), and then subject the victim to "digital confinement" — forcing them to remain on continuous video calls on Skype or WhatsApp while fraudsters dressed in police uniforms operate from a studio designed to look like a government office. This chunk establishes that there is NO concept of "Digital Arrest" under any Indian law — it is entirely fictitious — and that no legitimate government agency contacts citizens on WhatsApp or Skype for official legal proceedings. The I4C/NCTAU advisory TAU/ADV/003 from 6 March 2025 is the primary authority source.

**Keywords:** digital arrest, digital confinement, fake police, CBI impersonation, ED impersonation, narcotics parcel, FedEx scam, DHL scam, WhatsApp arrest, Skype arrest, I4C advisory, NCTAU

**Entities:** I4C, NCTAU, MHA, CBI, ED, Narcotics Control Bureau, RBI (impersonated), FedEx, DHL, WhatsApp, Skype, CERT-In

**Scam Type:** Digital Arrest  
**Fraud Category:** Identity & Impersonation Fraud  
**Attack Stage:** Initial Contact → Social Engineering → Financial Extortion  
**Attack Vector:** Vishing (IVR call), Video call  
**Communication Channel:** Phone call, WhatsApp, Skype  
**Platform:** WhatsApp, Skype  
**Payment Method:** Bank transfer, UPI, Cryptocurrency  
**Technology Used:** IVR systems, Caller ID spoofing, Video conferencing  
**Malware Family:** N/A  

**Psychological Triggers:**
- Fear of arrest and legal consequences
- Authority bias (impersonation of CBI/Police/ED)
- Isolation (digital confinement separates victim from support network)
- Urgency (immediate action demanded to avoid arrest)
- Shame (allegations of drug trafficking or money laundering)

**Victim Profile:** General public; professionals; senior citizens; individuals receiving unexpected parcels or who have financial accounts; people susceptible to authority-based intimidation.

**Financial Indicators:** Large one-time transfers demanded as "bail bonds," "clearance fees," or "case settlement amounts." Transactions range from ₹50,000 to several crores.

**Technical Indicators:** Spoofed Caller ID displaying government agency numbers; Skype/WhatsApp video calls with fake police station backgrounds; IVR robocalls.

**Detection Signals:**
- Caller claims to be from CBI/Police/ED via WhatsApp/Skype
- Victim is ordered not to speak to family members or disconnect the call
- A "digital arrest warrant" or "case number" is cited
- Caller demands money to settle the legal case immediately

**Red Flags:**
- No legitimate law enforcement agency conducts arrests or legal proceedings via video call
- Requests for money to settle criminal charges
- Being told to stay on video call continuously for hours
- Claims of narcotics/contraband found in a parcel in the victim's name

**Prevention Steps:**
1. Know that "Digital Arrest" has NO legal basis under Indian law
2. Do not share personal or financial information over phone or video calls from unknown authorities
3. Speak to a trusted family member or friend before taking any action
4. Verify the caller's identity by directly calling the nearest police station
5. Remember: STOP → THINK → ACT (I4C advisory)
6. If in doubt, call 1930 or report at cybercrime.gov.in

**Recovery Steps:**
1. End the call immediately
2. Do not make any payments
3. Report the incident at cybercrime.gov.in or call 1930
4. Provide details: fraudster phone number, Skype ID, video call screenshots
5. File an FIR at the nearest police station

**Official Guidance:** "There is no concept of Digital Arrest under any Indian Laws." — I4C, NCTAU. Citizens should follow @CyberDost for updates.

**Related Chunks:** KO-DIGITALAREST-002, KO-DIGITALAREST-003, KO-DIGITALAREST-004, KO-DIGITALAREST-005, KO-DIGITALAREST-006, KO-CALLERID-001, KO-IMPERSONATION-001

**Related Topics:** Caller ID Spoofing, Vishing, Extortion, Fake Law Enforcement, Boss Scam

**Questions This Chunk Answers:**
- What is Digital Arrest?
- Is Digital Arrest legal in India?
- How do Digital Arrest scams work?
- Can police arrest me via WhatsApp or Skype?
- What should I do if someone calls claiming to be CBI or ED?
- Is it real if someone says my parcel has drugs in it?

**Embedding Priority:** HIGHEST  
**Language:** English  
**Tags:** digital-arrest, impersonation, CBI, police, ED, vishing, extortion, I4C, NCTAU, WhatsApp, video-call, tier-1-authority

---

### KO-DIGITALAREST-002
**Chunk ID:** KO-DIGITALAREST-002  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Digital Arrest  
**Title:** Digital Arrest — Attack Lifecycle (Step-by-Step)  
**Chunk Number:** 2  
**Total Chunks:** 6  
**Source Documents:** ADVISORYTAU-ADV-003DigitalArrest06.03.2025.pdf, cert-in.pdf  
**Source Authority:** NCTAU / I4C / MHA, CERT-In  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** The complete step-by-step attack lifecycle of a Digital Arrest scam, from initial IVR contact to financial extortion.

**Detailed Context:** This chunk documents the full attack chain of a Digital Arrest scam: (1) An IVR robocall or spoofed number contacts the victim, claiming to be from a government agency. (2) The victim is told their Aadhaar / phone number / bank account is linked to a crime — typically narcotics in a FedEx/DHL parcel or a fake passport used for money laundering. (3) The victim is transferred to a "senior officer" (fraudster in police uniform) who issues a "digital arrest warrant" via WhatsApp or Skype. (4) The victim is placed under "digital confinement" — ordered to remain on video call continuously and not contact anyone. (5) The "court session" is conducted entirely on video call, where additional fake officials pronounce the victim "guilty." (6) A settlement amount (₹50,000 to crores) is demanded immediately to avoid arrest. (7) Victims transfer money via UPI, bank transfer, or cryptocurrency. (8) After payment, fraudsters may demand more money ("additional fees"), eventually cutting contact.

**Keywords:** digital arrest steps, IVR call, narcotics parcel, digital confinement, fake court, settlement amount, step-by-step attack

**Scam Type:** Digital Arrest  
**Attack Stage:** All stages (Complete Lifecycle)  
**Psychological Triggers:** Fear, Authority, Isolation, Urgency, Shame  

**Detection Signals:**
- Call received from unknown number claiming government agency
- Immediately asked to join a Skype/WhatsApp video call
- Fake government office backdrop visible on video call
- Officials in police uniform on camera
- Victim ordered to not speak to anyone

**Questions This Chunk Answers:**
- How does a Digital Arrest scam happen step by step?
- What do scammers do after the initial call in a Digital Arrest?
- What is a "digital court" in a scam?
- Why do scammers put victims on continuous video calls?

**Embedding Priority:** HIGH  
**Tags:** digital-arrest, attack-lifecycle, IVR, narcotics, fake-court, digital-confinement, I4C

---

### KO-DIGITALAREST-003
**Chunk ID:** KO-DIGITALAREST-003  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Digital Arrest  
**Title:** Digital Arrest — Psychological Manipulation Techniques  
**Chunk Number:** 3  
**Total Chunks:** 6  
**Source Documents:** ADVISORYTAU-ADV-003DigitalArrest06.03.2025.pdf, cert-in.pdf  
**Source Authority:** NCTAU / I4C, CERT-In  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Analysis of the psychological manipulation mechanisms that make Digital Arrest scams highly effective even against educated victims.

**Detailed Context:** Digital Arrest scams succeed because they exploit multiple powerful psychological levers simultaneously. (1) Authority and Legitimacy: The use of fake uniforms, official-looking Skype backgrounds, case numbers, and warrant terminology triggers deep-seated compliance with authority figures, particularly in a culture with significant reverence for government institutions. (2) Fear and Shame: Allegations of narcotics trafficking or money laundering carry extreme social stigma in India; victims fear both legal consequences AND public reputation damage, making them less likely to seek help. (3) Isolation Effect: The "digital confinement" strategy prevents victims from consulting family or friends who might identify the scam — a deliberate social engineering technique that severs the victim's support network. (4) Urgency and Manufactured Deadlines: Scammers create artificial time pressure ("the warrant is valid only for 2 hours," "you must transfer by midnight") that overwhelms the victim's rational decision-making. (5) Sunk Cost Trap: After investing hours on a distressing video call, victims rationalize that the situation must be real (otherwise "why would it take so long?"). The CERT-In handbook explicitly categorizes these as falling into four emotional exploitation quadrants: Authority & Trust, Fear & Intimidation, Urgency & Scarcity, and Hope & Excitement.

**Keywords:** psychological manipulation, authority bias, isolation, urgency, fear, shame, compliance, emotional exploitation

**Psychological Triggers:** Fear, Authority, Isolation, Urgency, Shame, Sunk Cost Fallacy  

**Questions This Chunk Answers:**
- Why do Digital Arrest scams work on educated people?
- How do scammers manipulate victims psychologically in Digital Arrest?
- Why do victims pay in Digital Arrest scams even when it seems fake?
- What emotional tactics do fraudsters use in Digital Arrest?

**Embedding Priority:** HIGH  
**Tags:** psychology, manipulation, digital-arrest, authority-bias, isolation, urgency, fear, CERT-In

---

### KO-DIGITALAREST-004
**Chunk ID:** KO-DIGITALAREST-004  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Digital Arrest  
**Title:** Digital Arrest — Detection Signals and Red Flags  
**Chunk Number:** 4  
**Total Chunks:** 6  
**Source Documents:** ADVISORYTAU-ADV-003DigitalArrest06.03.2025.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Comprehensive list of detection signals and red flags for identifying a Digital Arrest scam in real time.

**Detailed Context:** The following are definitive indicators that a communication is a Digital Arrest scam: (1) A government agency contacts you about a legal matter via WhatsApp, Skype, or any video call platform — real agencies use official written notices or in-person visits. (2) You are told your name/Aadhaar/phone number is linked to narcotics found in a FedEx/DHL parcel addressed internationally. (3) An "officer" asks you to join a video call and you see what appears to be a police station, court, or government office in the background — these are staged sets. (4) You are ordered to remain on video call continuously and not speak to any family member. (5) A "settlement amount" is mentioned that can make the case go away. (6) You are asked to transfer money immediately via UPI, NEFT, or cryptocurrency to settle the "case." (7) The caller uses intimidating legal language but cannot provide verifiable official credentials. (8) You receive a "warrant" or "case number" via WhatsApp message. (9) The caller's number shows international prefixes or is a regular mobile number — government agencies use registered numbers.

**Detection Signals (Ranked by Confidence):**
- CRITICAL: Being asked to transfer money to settle a criminal case
- CRITICAL: Being ordered to stay on video call and not talk to family
- HIGH: Government agency communicating via WhatsApp/Skype
- HIGH: Narcotics/contraband linked to your parcel
- MEDIUM: Staged police station background on video
- MEDIUM: Caller ID showing mobile number for CBI/ED/Police

**Questions This Chunk Answers:**
- How do I know if a call is a Digital Arrest scam?
- What are the warning signs of Digital Arrest?
- How can I tell if a police call is fake?
- Is a video call from someone in a police uniform real?

**Embedding Priority:** HIGH  
**Tags:** digital-arrest, detection, red-flags, warning-signs, I4C

---

### KO-DIGITALAREST-005
**Chunk ID:** KO-DIGITALAREST-005  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Digital Arrest  
**Title:** Digital Arrest — Prevention Framework  
**Chunk Number:** 5  
**Total Chunks:** 6  
**Source Documents:** ADVISORYTAU-ADV-003DigitalArrest06.03.2025.pdf, cert-in.pdf  
**Source Authority:** NCTAU / I4C, CERT-In  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Official I4C/CERT-In prevention framework and citizen guidance for avoiding Digital Arrest scams.

**Detailed Context:** The following prevention framework is based on official I4C (NCTAU) Advisory TAU/ADV/003 and CERT-In's Digital Safety Compass: (1) EDUCATE YOURSELF: Know that Digital Arrest has no legal basis in India. No law enforcement agency will arrest you via video call. (2) VERIFY IMMEDIATELY: If you receive such a call, hang up and independently call your nearest police station using their publicly listed number to verify the claim. (3) DO NOT ISOLATE: Immediately tell a trusted family member or friend about the call. Fraudsters depend on isolating victims. (4) NEVER TRANSFER MONEY: Under no circumstances should you pay any "bail," "fine," or "settlement fee" based on an unverified video call demand. (5) DO NOT SHARE INFORMATION: Do not share your Aadhaar number, bank account details, OTPs, or any financial information during such calls. (6) FOLLOW THE 3-STEP RULE (I4C): STOP — Do not act immediately. THINK — Assess the situation rationally. ACT — Report to 1930 or cybercrime.gov.in. (7) USE OFFICIAL CHANNELS: All genuine government communications about legal proceedings come via registered post or official court summons, not WhatsApp.

**Prevention Steps:**
1. Know Digital Arrest has no legal basis
2. Verify via local police station independently
3. Tell family immediately
4. Never pay money based on video calls
5. Do not share personal/financial info
6. Follow STOP → THINK → ACT
7. Report to 1930 / cybercrime.gov.in

**Questions This Chunk Answers:**
- How can I protect myself from Digital Arrest scams?
- What should I do if I receive a Digital Arrest call?
- How do I verify if a government call is genuine?
- What is the STOP THINK ACT framework?

**Embedding Priority:** HIGH  
**Tags:** digital-arrest, prevention, I4C, CERT-In, 1930, cybercrime-portal

---

### KO-DIGITALAREST-006
**Chunk ID:** KO-DIGITALAREST-006  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Digital Arrest  
**Title:** Digital Arrest — Recovery and Reporting Steps  
**Chunk Number:** 6  
**Total Chunks:** 6  
**Source Documents:** ADVISORYTAU-ADV-003DigitalArrest06.03.2025.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Official recovery steps for victims who have already transferred money or provided personal information in a Digital Arrest scam.

**Detailed Context:** If you or someone you know has fallen victim to a Digital Arrest scam, the following immediate recovery actions should be taken in order: (1) CEASE PAYMENT IMMEDIATELY: Do not make any further transfers regardless of continued threats from the fraudsters. (2) PRESERVE EVIDENCE: Save all communications — call logs, screenshots of WhatsApp/Skype calls, messages, account numbers you transferred to, and any "warrants" or "documents" received. (3) CONTACT YOUR BANK: Call your bank's fraud helpline immediately and request a freeze or recall of the transferred funds. Provide the destination account details. Speed is critical — funds can sometimes be recalled within the same day. (4) REPORT TO 1930: Call the National Cyber Crime Helpline 1930 immediately. This triggers the Citizen Financial Cyber Fraud Reporting and Management System (CFCFRMS) to freeze accounts. (5) FILE ON CYBERCRIME.GOV.IN: Register a detailed complaint on the National Cyber Crime Reporting Portal with all evidence. (6) FILE AN FIR: Visit your nearest police station and file a First Information Report. (7) INFORM FAMILY AND FRIENDS: Alert your social circle to prevent additional victims being targeted via your information.

**Recovery Steps (Ordered by Priority):**
1. Stop all further payments
2. Preserve all evidence (screenshots, call logs, account numbers)
3. Call bank fraud helpline immediately
4. Call 1930 (National Cyber Crime Helpline)
5. Report at cybercrime.gov.in
6. File FIR at nearest police station
7. Alert family and friends

**Questions This Chunk Answers:**
- I already paid money in a Digital Arrest scam — what do I do?
- How do I report a Digital Arrest scam?
- Can I get my money back after a Digital Arrest scam?
- What is the cybercrime helpline number in India?

**Embedding Priority:** HIGH  
**Tags:** digital-arrest, recovery, reporting, 1930, cybercrime-portal, FIR, bank-freeze

---

## KNOWLEDGE DOMAIN 2: QR CODE FRAUD

---

### KO-QR-001
**Chunk ID:** KO-QR-001  
**Parent Topic:** Payment Fraud  
**Subtopic:** QR Code Scam  
**Title:** QR Code Fraud — Overview and Mechanics  
**Chunk Number:** 1  
**Total Chunks:** 5  
**Source Documents:** CybercriminalsTamperingwithQRCodestodefraudCitizens.pdf, cert-in.pdf  
**Source Authority:** I4C / MHA, CERT-In  
**Authority Level:** Tier 1  
**Publication Date:** April 26, 2022  
**Trust Score:** 10/10  

**Summary:** Complete explanation of how QR code fraud works, including physical tampering, digital redirection, and payment deception — with the critical misconception that QR codes can "send" money to victims.

**Detailed Context:** This chunk explains the complete mechanics of QR-code based payment fraud in the Indian context. QR codes (Quick Response codes) are two-dimensional barcodes that smartphones can scan to access websites, initiate downloads, or trigger payment transactions. Fraudsters exploit QR codes in two primary ways: (1) PHYSICAL TAMPERING: Fraudsters place fraudulent QR code stickers on top of legitimate merchant QR codes at shops, petrol stations, restaurants, and other payment points. When a customer scans the tampered code, they send payment to the fraudster's account instead of the merchant's. (2) DIGITAL DECEPTION: Fraudsters share QR codes via WhatsApp, SMS, or social media claiming the victim has won a prize, needs to receive a refund, or must complete a payment verification — framing the QR scan as a way to RECEIVE money. In reality, scanning a payment QR code initiates a DEBIT (sends money out). Victims who believe they are "accepting" money actually send it. This exploits the widespread confusion among users who do not understand the directional nature of UPI QR codes. Additional attack vectors include embedding malicious URLs in QR codes that redirect to phishing sites or trigger malware downloads.

**Keywords:** QR code fraud, QR tampering, fake QR payment, UPI QR, receive money QR, QR code sticker, phishing QR

**Scam Type:** QR Code Fraud  
**Fraud Category:** Payment Fraud  
**Attack Stage:** Social Engineering → Payment Execution  
**Attack Vector:** Physical QR tampering, Digital QR sharing  
**Communication Channel:** WhatsApp, SMS, In-person, Physical merchant point  
**Payment Method:** UPI, QR-based payment  
**Technology Used:** QR codes, UPI payment system  

**Psychological Triggers:**
- Convenience (contactless payment culture)
- Trust in physical merchant QR codes
- Greed (belief they will receive money)
- Confusion (not understanding QR code directionality)

**Victim Profile:** Merchants (who have their QR codes tampered), customers (who scan tampered codes), individuals who receive QR codes claiming they can receive payment or prizes.

**Detection Signals:**
- QR code sticker appears slightly raised or has a different texture than the underlying display
- After scanning a QR code, you are prompted to ENTER a UPI PIN (this is a PAYMENT, not a receipt)
- A stranger sends you a QR code claiming you need to scan it to receive a refund or payment

**Red Flags:**
- Any claim that scanning a QR code will result in receiving money (NEVER TRUE — scanning sends money)
- QR code received via WhatsApp from an unknown contact for payment
- Physical QR code at a merchant looks tampered, pasted, or has a different appearance
- QR code redirects to a website asking for login credentials

**Prevention Steps:**
1. Remember: Scanning a QR code to RECEIVE money is IMPOSSIBLE — it always sends money
2. Do not enter UPI PIN if someone says you need to "accept" payment via QR
3. Verify physical QR codes — check if they look tampered or have sticker overlays
4. Never scan QR codes received from unknown sources via WhatsApp or SMS
5. Always verify the payment destination name shown on UPI before completing
6. For payments at merchants, manually type in the UPI ID or confirm the payee name

**Recovery Steps:**
1. If money is debited via QR fraud, immediately contact your bank
2. Report to 1930 (National Cyber Crime Helpline)
3. Report at cybercrime.gov.in with transaction details

**Questions This Chunk Answers:**
- Can QR codes steal money?
- How do fake QR payments work?
- Can receiving money require scanning a QR code?
- How can I verify if a QR code is genuine?
- Is it safe to scan a QR code to receive a refund?
- What happens when I scan a merchant's QR code?

**Related Chunks:** KO-QR-002, KO-QR-003, KO-QR-004, KO-QR-005, KO-UPI-001, KO-OTP-001  
**Embedding Priority:** HIGHEST  
**Tags:** QR-code, UPI, payment-fraud, QR-tampering, phishing, I4C, CERT-In

---

### KO-QR-002
**Chunk ID:** KO-QR-002  
**Parent Topic:** Payment Fraud  
**Subtopic:** QR Code Scam  
**Title:** QR Code Fraud — Physical Tampering Attack Method  
**Chunk Number:** 2  
**Total Chunks:** 5  
**Source Documents:** CybercriminalsTamperingwithQRCodestodefraudCitizens.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Detailed explanation of how fraudsters physically tamper with merchant QR codes using sticker overlays.

**Detailed Context:** One of the most sophisticated physical attacks in the QR fraud ecosystem is the sticker-overlay attack. Fraudsters print QR code stickers that are identical in size, color, and framing to the authentic merchant QR codes displayed at shops, petrol pumps, restaurants, kirana stores, street vendors, and toll booths. They visit the premises, often posing as customers or during busy periods, and place their fraudulent QR sticker directly over the merchant's original QR code. The sticker seamlessly replaces the original code. When a legitimate customer scans the code, the payment goes to the fraudster's linked account instead of the merchant. The merchant may remain unaware for days or weeks, during which significant sums accumulate in the fraudster's account. This attack is particularly dangerous because: (1) The sticker looks identical to the original, making detection extremely difficult for ordinary users. (2) Payment confirmation shows a different payee name, but users rarely verify. (3) Both the victim (customer) and the secondary victim (merchant) suffer — the customer loses money and the merchant doesn't receive payment.

**Keywords:** QR sticker attack, physical QR tampering, merchant QR fraud, overlay attack, petrol pump QR

**Unique Fact:** The I4C advisory specifically mentions the use of sticker overlays as the primary physical attack vector — a detail not found in general awareness content.

**Questions This Chunk Answers:**
- How do criminals tamper with QR codes physically?
- Can a QR code sticker at a shop be fake?
- How do I check if a merchant's QR code is real?

**Embedding Priority:** HIGH  
**Tags:** QR-tampering, physical-attack, sticker, merchant-fraud, I4C

---

### KO-QR-003
**Chunk ID:** KO-QR-003  
**Parent Topic:** Payment Fraud  
**Subtopic:** QR Code Scam  
**Title:** QR Code Fraud — "Receive Money" Deception Tactic  
**Chunk Number:** 3  
**Total Chunks:** 5  
**Source Documents:** CybercriminalsTamperingwithQRCodestodefraudCitizens.pdf, cert-in.pdf  
**Source Authority:** I4C, CERT-In  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** The most common QR fraud tactic: convincing victims that scanning a QR code is how they receive money — a complete misrepresentation of how UPI QR payments work.

**Detailed Context:** The "receive money via QR" deception is one of the most successful social engineering tactics in Indian payment fraud. The UPI system supports QR-initiated payments, but these are always payment requests (debits) — never credits to the scanner. Fraudsters exploit the widespread lack of understanding of this technical reality. Common scenarios include: (1) ONLINE MARKETPLACE SCAM: Seller lists item on OLX/Facebook Marketplace. Buyer claims to be paying more than the asking price and says they will "send money" via a QR code. Seller scans and enters UPI PIN, losing money. (2) REFUND SCAM: Fraudster calls as a "customer service agent" offering a refund. Claims the refund will be sent via a QR code the victim must scan and "confirm" with their PIN. (3) ARMY RENTAL SCAM: Fraudster posing as an Army officer says the security deposit will be sent via UPI "request for money" — entering PIN to accept the "request" actually completes the payment outward. The CERT-In handbook specifically warns: "Never share your UPI PIN/OTP to receive money — you only need to enter these to send money."

**Official Guidance:** CERT-In: "Never share your UPI PIN or OTP to receive money. You only need to enter these to send money."

**Questions This Chunk Answers:**
- Does scanning a QR code send or receive money?
- I was told to scan a QR code to receive a refund — is this safe?
- Can I receive money by entering my UPI PIN?
- How do fraudsters use fake QR codes to steal money?

**Embedding Priority:** HIGHEST  
**Tags:** UPI-PIN, receive-money, QR-deception, OLX-fraud, refund-scam, CERT-In

---

### KO-QR-004
**Chunk ID:** KO-QR-004  
**Parent Topic:** Payment Fraud  
**Subtopic:** QR Code Scam  
**Title:** QR Code Fraud — Malicious URL and Malware Delivery via QR  
**Chunk Number:** 4  
**Total Chunks:** 5  
**Source Documents:** CybercriminalsTamperingwithQRCodestodefraudCitizens.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** How QR codes are used to deliver phishing URLs and malware by embedding malicious web addresses.

**Detailed Context:** Beyond payment fraud, QR codes are used as a delivery mechanism for malicious URLs and malware. A scanned QR code can redirect to any URL — including phishing websites designed to steal login credentials, pages that trigger automatic APK downloads, or websites that exploit browser vulnerabilities to install malware silently. Attack scenarios include: (1) Fraudulent QR codes on posters, flyers, or in email attachments that lead to phishing sites mimicking banks or e-commerce platforms. (2) QR codes shared in messaging apps that trigger app downloads from non-official sources when scanned. (3) QR codes at public venues (parking lots, restaurants) that redirect to pages requesting "WiFi login" credentials — actually credential harvesting pages. The I4C advisory notes that malicious QR codes can be designed to "obtain login information and financial details" or "embed malware that can steal your location information and personal data." Users should always preview the URL before opening it after a QR scan, and never proceed if the URL looks suspicious or asks for sensitive information.

**Questions This Chunk Answers:**
- Can a QR code install malware on my phone?
- Can a QR code steal my password?
- Is it safe to scan QR codes on posters?
- How do I check if a QR code is safe before scanning?

**Embedding Priority:** MEDIUM  
**Tags:** QR-malware, QR-phishing, URL-redirect, malicious-QR, I4C

---

### KO-QR-005
**Chunk ID:** KO-QR-005  
**Parent Topic:** Payment Fraud  
**Subtopic:** QR Code Scam  
**Title:** QR Code Fraud — Prevention, Detection, and Official Guidelines  
**Chunk Number:** 5  
**Total Chunks:** 5  
**Source Documents:** CybercriminalsTamperingwithQRCodestodefraudCitizens.pdf, cert-in.pdf  
**Source Authority:** I4C, CERT-In  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Comprehensive prevention checklist and official I4C/CERT-In guidelines for safely using QR codes.

**Detailed Context:** Official prevention guidance from I4C and CERT-In for QR code safety: (1) CHECK THE URL: After scanning a QR code, always review the URL it opens before proceeding. If it looks suspicious, close it immediately. (2) DO NOT ENTER SENSITIVE INFORMATION: Never enter bank credentials, UPI PINs, passwords, or OTPs on websites opened via QR code unless you are 100% certain of the site's legitimacy. (3) VERIFY PHYSICAL CODES: Before scanning merchant QR codes, gently check if a sticker has been placed over the original. If the code looks tampered, inform the merchant. (4) VERIFY PAYEE NAME: After scanning any payment QR code, verify the payee's name displayed on the UPI app before entering PIN. If the name doesn't match the expected merchant, cancel immediately. (5) DO NOT DOWNLOAD APPS VIA QR: Never download applications by scanning a QR code — always use official app stores (Google Play, Apple App Store). (6) VERIFY BEFORE PAYING: For online transactions, verify the payment link directly by calling the sender via official contact numbers. (7) MANUAL ENTRY PREFERRED: For sensitive payments, manually type in the UPI ID rather than scanning a QR code. (8) REPORT: Report any suspicious QR code fraud at cybercrime.gov.in or call 1930.

**Prevention Steps (Complete List):**
1. Always preview URL before proceeding after QR scan
2. Never enter PIN/OTP on sites opened via QR unless verified
3. Check physical QR codes for sticker overlays
4. Verify payee name on UPI app before payment
5. Never download apps via QR code
6. Call the sender to verify before large payments
7. Prefer manual UPI ID entry over QR scanning
8. Report at cybercrime.gov.in / 1930

**Questions This Chunk Answers:**
- What precautions should I take with QR codes?
- How do I safely use QR codes for payments?
- What does I4C say about QR code safety?
- How do I report a QR code scam?

**Embedding Priority:** HIGH  
**Tags:** QR-prevention, UPI-safety, I4C, CERT-In, 1930, cybercrime-portal

---

## KNOWLEDGE DOMAIN 3: FAKE CUSTOMER CARE / TECH SUPPORT SCAM

---

### KO-FAKECC-001
**Chunk ID:** KO-FAKECC-001  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Fake Customer Care  
**Title:** Fake Customer Care Scam — Overview  
**Chunk Number:** 1  
**Total Chunks:** 6  
**Source Documents:** CybercriminalsusingFakeCustomerCareNumberstodefraudcitizens.pdf, 03_Tech_Support_Scam.pdf, cert-in.pdf  
**Source Authority:** I4C / MHA (primary), CERT-In, Curated Typology  
**Authority Level:** Tier 1 (primary), Tier 2 (supplementary)  
**Publication Date:** March 21, 2022 (I4C)  
**Trust Score:** 10/10  

**Summary:** Fake customer care scams exploit consumers searching for helpline numbers by pushing fraudulent contact numbers to the top of search engine results and maps, then impersonating legitimate bank/company representatives.

**Detailed Context:** This chunk explains how fake customer care scams work in the Indian context. Fraudsters use two primary vectors to inject their fake helpline numbers into the consumer's search experience: (1) SEO POISONING: They use black-hat SEO techniques to artificially rank their fake customer care numbers at the top of Google search results for queries like "SBI customer care number," "Amazon helpline India," or "HDFC bank fraud complaint." (2) GOOGLE MAPS MANIPULATION: They edit the contact details of legitimate businesses on Google Maps, replacing the real number with a fraudulent one. Additionally, they monitor social media platforms (Twitter, Facebook) for users complaining about services and respond rapidly with fake "official" numbers. When a victim calls the fake number, the fraudster poses as a bank representative or company employee, alleges an issue with the victim's account, and then requests OTPs, PINs, CVVs, or instructs the victim to transfer funds to a "secure account." In tech support variants, they guide victims to install remote access software (AnyDesk, TeamViewer) to gain full control of the victim's device and banking apps.

**Keywords:** fake customer care, fake helpline, SEO poisoning, Google Maps fraud, impersonation, tech support scam, remote access fraud

**Scam Type:** Fake Customer Care  
**Fraud Category:** Identity & Impersonation Fraud  
**Attack Stage:** Discovery → Contact → Social Engineering → Financial Fraud  
**Attack Vector:** Search engine manipulation, Social media monitoring, Cold calling  
**Communication Channel:** Phone call, WhatsApp, Social media  
**Payment Method:** Bank transfer, OTP-based UPI, Remote access  
**Technology Used:** SEO manipulation, Google Maps editing, AnyDesk, TeamViewer  

**Psychological Triggers:**
- Frustration and desperation of consumers seeking customer support
- Trust in top search results (authority of Google ranking)
- Authority (impersonation of legitimate bank/company)
- Fear of account suspension or fraud

**Victim Profile:** Consumers searching for customer care numbers online; users who have recently complained about a service on social media; individuals who encounter tech issues and seek support.

**Detection Signals:**
- Customer care number was found via Google search (not official website)
- Agent asks for OTP, PIN, or CVV during the call
- Agent asks you to install AnyDesk or TeamViewer
- Agent asks you to transfer money to a "safe account"
- Agent asks you to remain on call while making a transaction

**Red Flags:**
- Any customer service agent asking for OTP, PIN, or CVV (legitimate agents NEVER do this)
- Being asked to download remote access software for "technical support"
- Agent offering to transfer money FROM your account for "verification"
- Number found on Google Maps or Google Search — always verify against official website

**Prevention Steps:**
1. ALWAYS refer to the official company website for customer care numbers — never trust Google search results alone
2. Never provide OTP, PIN, CVV, or passwords to any caller claiming to be bank/company staff
3. Never install remote access apps (AnyDesk, TeamViewer) at the request of unsolicited callers
4. Verify Google Maps numbers against the official website before calling
5. If you find a fake number — report it on cybercrime.gov.in AND to Google/Google Maps

**Recovery Steps:**
1. If you shared OTP/PIN — contact your bank immediately to block transactions
2. If you installed remote access software — disconnect internet, uninstall the software, and have device checked
3. Report to 1930 and cybercrime.gov.in
4. Change all passwords immediately

**Official Guidance:** I4C advisory states: "Always refer to the official website of companies to find authentic customer care numbers." Legitimate bank representatives will NEVER ask for OTP, PIN, or CVV.

**Questions This Chunk Answers:**
- How do fake customer care scams work?
- Can a customer care agent ask for my OTP?
- Is the customer care number I found on Google safe?
- How do fraudsters manipulate Google search for fake helplines?
- What should I never tell a customer care agent on the phone?
- How do fraudsters monitor social media complaints?

**Related Chunks:** KO-FAKECC-002 through 006, KO-CALLERID-001, KO-REMOTACCESS-001  
**Embedding Priority:** HIGHEST  
**Tags:** fake-customer-care, SEO-poisoning, Google-Maps, OTP, remote-access, AnyDesk, TeamViewer, I4C

---

### KO-FAKECC-002
**Chunk ID:** KO-FAKECC-002  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Fake Customer Care  
**Title:** Fake Customer Care — Tech Support Variant (Remote Access Fraud)  
**Chunk Number:** 2  
**Total Chunks:** 6  
**Source Documents:** 03_Tech_Support_Scam.pdf, CybercriminalsusingFakeCustomerCareNumberstodefraudcitizens.pdf  
**Source Authority:** Curated Typology (Tier 2), I4C (Tier 1)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** The tech support variant of fake customer care fraud, where fraudsters gain remote access to victim's devices via AnyDesk or TeamViewer, then commit financial fraud and install persistent malware.

**Detailed Context:** The tech support scam is a high-impact variant of fake customer care fraud. The attack proceeds as follows: (1) INITIAL CONTACT: Victims may receive pop-up alerts on their computer claiming their device is infected with a virus, with a toll-free number to call — or they call a fake customer care number found online. (2) FEAR INDUCTION: The "support agent" claims to show "evidence" of the infection by opening Windows Event Viewer (which always shows harmless errors) and presenting them as proof of malware. (3) REMOTE ACCESS REQUEST: The agent guides the victim to install AnyDesk or TeamViewer (legitimate remote access tools repurposed for fraud) and provides an access code. (4) DEVICE TAKEOVER: Once connected, the fraudster has full control of the victim's screen, files, and applications, including banking apps and email. (5) FINANCIAL FRAUD: The fraudster may transfer funds while "pretending to install software," open banking portals and conduct transactions, or show false balances to confuse the victim. (6) SECONDARY EXTORTION: Even after the primary fraud, fraudsters often install persistent malware (RATs — Remote Access Trojans) or keyloggers for ongoing data theft and secondary extortion. The curated typology document identifies this as a "Dual Threat Model" — combining social engineering fear with genuine technical capability. Official guidance from CERT-In: "Tech companies do not make unsolicited calls demanding remote access or payment."

**Psychological Triggers:** Fear of device compromise, Authority (posing as Microsoft/Google support), Urgency ("your device will be locked in 5 minutes"), Reciprocity (framing as a service being done for you)

**Technical Indicators:** Malicious pop-up ad networks, fake alert screens, legitimate remote-access tools repurposed, toll-free numbers leased for operations

**Unique Fact:** Tech support scams are unique in that they combine pure social engineering with ACTUAL technical capability — fraudsters genuinely gain remote access and often install persistent malware even after the initial payment.

**Questions This Chunk Answers:**
- Can a tech support scam install malware on my computer?
- Should I install AnyDesk if customer support asks me to?
- How do tech support scammers get access to my computer?
- What happens after I give someone AnyDesk access?

**Embedding Priority:** HIGH  
**Tags:** tech-support, remote-access, AnyDesk, TeamViewer, RAT, malware, I4C, CERT-In

---

### KO-FAKECC-003
**Chunk ID:** KO-FAKECC-003  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Fake Customer Care  
**Title:** Fake Customer Care — Electricity Bill / Utility Fraud Variant  
**Chunk Number:** 3  
**Total Chunks:** 6  
**Source Documents:** FakeSMSsrelatedtounpaidElectricityBilltodupecitizens.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** May 10, 2022  
**Trust Score:** 10/10  

**Summary:** The utility fraud variant of fake customer care scams, where fraudsters send threatening SMS about electricity disconnection to induce fear and trick victims into remote access and payment fraud.

**Detailed Context:** This variant exploits the fear of immediate utility disruption. The attack chain: (1) SMISHING: Victim receives an SMS claiming their electricity bill is overdue and their power will be disconnected imminently (often specifying "tonight at 9:30 PM" to create precise fear). (2) CALL REDIRECT: The SMS contains a contact number for an "electricity officer" to avoid disconnection. (3) IMPERSONATION: When called, the fraudster poses as an electricity board officer, claims there is an urgent payment issue, and asks for bank details to "verify previous payments." (4) REMOTE ACCESS: The "officer" asks the victim to install AnyDesk or TeamViewer under the pretext of technical verification, then steals banking credentials or initiates transactions. The I4C advisory specifically highlights the psychological tactic of naming a specific disconnection time ("tonight at 9:30 PM") to induce panic and eliminate rational thinking. Victims frequently comply because they cannot verify the claim quickly and fear a night without electricity.

**Psychological Triggers:** Fear of immediate utility disruption, specific time-based urgency ("disconnected tonight"), inability to quickly verify the claim

**Unique Fact:** The specific disconnection time ("tonight at 9:30 PM") is a precision psychological weapon designed to induce panic and force irrational action.

**Questions This Chunk Answers:**
- Is an SMS about unpaid electricity bill threatening disconnection real?
- How do electricity bill scams work?
- Should I call the number in an SMS about power disconnection?
- Do electricity companies ask you to install AnyDesk?

**Embedding Priority:** HIGH  
**Tags:** electricity-bill, smishing, utility-fraud, AnyDesk, panic, urgency, I4C

---

### KO-FAKECC-004
**Chunk ID:** KO-FAKECC-004  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Fake Customer Care  
**Title:** Fake Customer Care — Social Media Monitoring Tactic  
**Chunk Number:** 4  
**Total Chunks:** 6  
**Source Documents:** CybercriminalsusingFakeCustomerCareNumberstodefraudcitizens.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** How fraudsters actively monitor social media platforms (Twitter/X, Facebook) to identify frustrated customers and respond with fake helpline numbers.

**Detailed Context:** A sophisticated and proactive variant of fake customer care fraud involves real-time social media monitoring. Fraudsters use automated tools and manual monitoring to track public complaints on Twitter/X and Facebook with keywords like "customer care complaint," bank names, e-commerce platforms, or utility companies. When a user publicly posts a complaint seeking help, the fraudster — posing as an official customer care account — replies within minutes with a fake helpline number or asks the victim to DM their contact details. This approach is highly effective because: (1) The victim has already expressed frustration and urgency publicly. (2) The quick response from a "brand account" (even if fake) creates an impression of genuine service. (3) The interaction appears to be initiated by the victim, reducing suspicion. The I4C advisory explicitly states that "fraudsters meticulously monitor consumer complaints on Social Media (Twitter, Facebook) and respond quickly" — this is unique intelligence not found in generic awareness content.

**Unique Fact (I4C-sourced):** Fraudsters systematically monitor social media complaint feeds and are ready to respond within minutes of a complaint being posted.

**Questions This Chunk Answers:**
- How do fake customer care accounts on social media work?
- Is it safe to post about my bank complaint on Twitter?
- Can fraudsters reply to my tweets pretending to be my bank?

**Embedding Priority:** MEDIUM  
**Tags:** social-media-monitoring, Twitter-fraud, Facebook-fraud, fake-brand-account, I4C

---

### KO-FAKECC-005
**Chunk ID:** KO-FAKECC-005  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Fake Customer Care  
**Title:** Fake Customer Care — Detection Signals and Red Flags  
**Chunk Number:** 5  
**Total Chunks:** 6  
**Source Documents:** CybercriminalsusingFakeCustomerCareNumberstodefraudcitizens.pdf, 03_Tech_Support_Scam.pdf  
**Source Authority:** I4C, Curated Typology  
**Authority Level:** Tier 1+2  
**Trust Score:** 10/10  

**Summary:** Comprehensive detection signals and red flags to identify fake customer care attempts.

**Detection Signals (Ranked):**
- CRITICAL: Agent asks for OTP, PIN, CVV, or account password
- CRITICAL: Agent asks to install AnyDesk, TeamViewer, or any remote-access app
- CRITICAL: Agent asks to transfer money to a "secure" or "verification" account
- HIGH: Number was found via Google Search / Google Maps (not official website)
- HIGH: Agent found you via social media response
- HIGH: Agent asks to remain on call during a bank transaction
- HIGH: Agent cannot provide verifiable employee ID or official email
- MEDIUM: Call is from a generic mobile number rather than a registered corporate line
- MEDIUM: Caller uses excessive urgency or threatens immediate consequences

**Questions This Chunk Answers:**
- How do I know if a customer care call is fake?
- What questions should a real bank agent never ask?
- What are warning signs of a tech support scam call?

**Embedding Priority:** HIGH  
**Tags:** detection, red-flags, fake-customer-care, OTP, AnyDesk, I4C

---

### KO-FAKECC-006
**Chunk ID:** KO-FAKECC-006  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Fake Customer Care  
**Title:** Fake Customer Care — Prevention and Recovery  
**Chunk Number:** 6  
**Total Chunks:** 6  
**Source Documents:** CybercriminalsusingFakeCustomerCareNumberstodefraudcitizens.pdf, 03_Tech_Support_Scam.pdf, cert-in.pdf  
**Source Authority:** I4C, CERT-In  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Official prevention and recovery framework for fake customer care and tech support scams.

**Prevention Steps:**
1. Find customer care numbers ONLY on official company websites (not search engines)
2. Never provide OTP, PIN, CVV, or password to any caller
3. Never install remote access software at a caller's request
4. Verify social media accounts have official verification badges
5. Report fake Google Maps listings to Google directly
6. Use reverse phone number lookup to verify caller authenticity
7. Hang up and call back using the number on your bank card or official website

**Recovery Steps:**
1. Disconnect internet and end the call if remote access was given
2. Uninstall all remote-access software installed at the caller's request
3. Have your device checked by a trusted technician for malware
4. Contact your bank immediately to block transactions and change credentials
5. Change all passwords — banking, email, social media
6. Run a full antivirus scan
7. Report to 1930 and cybercrime.gov.in
8. Monitor credit score and bank statements for unusual activity

**Questions This Chunk Answers:**
- What do I do after being tricked by a fake customer care agent?
- How do I remove malware after a tech support scam?
- How do I protect myself from fake helpline scams?

**Embedding Priority:** HIGH  
**Tags:** prevention, recovery, fake-customer-care, tech-support, 1930, cybercrime-portal, I4C

---

## KNOWLEDGE DOMAIN 4: ROMANCE SCAM / PIG BUTCHERING

---

### KO-ROMANCE-001
**Chunk ID:** KO-ROMANCE-001  
**Parent Topic:** Social Engineering  
**Subtopic:** Romance Scam  
**Title:** Romance Scam — Overview and Definition  
**Chunk Number:** 1  
**Total Chunks:** 6  
**Source Documents:** CybercrimeInformation-130.pdf, 02_Romance_Scam.pdf, ADVISORY-Matriminy Scam.pdf, cert-in.pdf  
**Source Authority:** I4C (Tier 1), Curated Typology (Tier 2), CERT-In (Tier 1)  
**Authority Level:** Tier 1 primary  
**Publication Date:** Aug 2021 (I4C), Oct 2025 (NCTAU)  
**Trust Score:** 10/10  

**Summary:** Comprehensive overview of romance scams including variants (pig butchering, matrimonial scams, sextortion), key mechanics, and the spectrum of emotional manipulation used.

**Detailed Context:** Romance scams (also called sweetheart scams or online dating fraud) are a category of fraud in which criminals fabricate romantic or emotional relationships with victims online, with the sole objective of financial exploitation. The scam operates across multiple platforms including dating apps (Tinder, Bumble, Hinge), matrimonial sites (Jeevansaathi, Shaadi.com, BharatMatrimony), and general social media (Facebook, Instagram). Fraudsters create fake profiles using stolen photos — typically of attractive models or military personnel — and invest weeks or months building emotional intimacy before introducing a financial angle. The modern "pig butchering" (SHA ZHU PAN) variant combines romance with investment fraud: the scammer builds trust, introduces the victim to a "lucrative investment opportunity" (cryptocurrency, trading), and gradually increases the victim's investment until withdrawing the fraudster cuts contact. The NCTAU advisory (TAU/ADV/006) specifically documents the exploitation of matrimonial platforms in India, noting that fraudsters use age and income filters to systematically identify and target financially well-off individuals — a unique and alarming intelligence detail.

**Keywords:** romance scam, pig butchering, sha zhu pan, matrimonial scam, love bombing, dating fraud, sextortion, catfishing, Tinder, Jeevansaathi

**Scam Type:** Romance Scam, Pig Butchering  
**Fraud Category:** Social Engineering  
**Attack Stage:** Target Selection → Trust Building → Financial Request  
**Attack Vector:** Dating apps, Matrimonial platforms, Social media  
**Communication Channel:** WhatsApp, Telegram, Dating apps, Email  
**Platform:** Tinder, Bumble, Jeevansaathi, Shaadi.com, Facebook, Instagram  
**Payment Method:** Bank transfer, UPI, Cryptocurrency  

**Psychological Triggers:**
- Loneliness and desire for companionship
- Love bombing (rapid affection overwhelming rational thought)
- Reciprocity (obligation to help after receiving emotional investment)
- Sunk cost fallacy (continuation due to time/money already invested)
- Hope and excitement of a new relationship
- Social isolation (scammer gradually isolates victim from real support network)

**Victim Profile:**
- Single, divorced, or widowed individuals
- Financially secure individuals (specifically targeted on matrimonial platforms via filters)
- People experiencing loneliness or social isolation
- Increasingly: younger adults on mainstream apps (not just older populations)

**Unique Facts:**
1. NCTAU (I4C): Fraudsters use age and income filters on matrimonial platforms to target wealthy victims systematically
2. Curated Typology: Dual trauma — financial AND emotional trauma (loss of perceived genuine relationship)
3. I4C: Romance scammers are often part of larger organized criminal networks, posing a physical safety risk

**Questions This Chunk Answers:**
- What is a romance scam?
- How do romance scammers choose their victims?
- What is pig butchering?
- How do matrimonial site scams work?
- What is love bombing in scams?
- Are dating app scams connected to investment fraud?

**Related Chunks:** KO-ROMANCE-002 through 006, KO-INVEST-001, KO-CRYPTO-001  
**Embedding Priority:** HIGH  
**Tags:** romance-scam, pig-butchering, matrimonial, love-bombing, I4C, NCTAU, CERT-In

---

### KO-ROMANCE-002
**Chunk ID:** KO-ROMANCE-002  
**Parent Topic:** Social Engineering  
**Subtopic:** Romance Scam  
**Title:** Romance Scam — Attack Lifecycle (Complete)  
**Chunk Number:** 2  
**Total Chunks:** 6  
**Source Documents:** 02_Romance_Scam.pdf, ADVISORY-Matriminy Scam.pdf, CybercrimeInformation-130.pdf  
**Source Authority:** Curated Typology (Tier 2), NCTAU/I4C (Tier 1)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** The complete step-by-step attack lifecycle of romance scams from initial profile creation to financial extraction and disappearance.

**Detailed Context:** The romance scam lifecycle follows a consistent pattern: (1) PROFILE CREATION: Fraudsters build compelling fake profiles using stolen photos of attractive models or military/overseas personnel. They craft detailed backstories (working abroad, engineer on an oil rig, doctor in a war zone). (2) INITIAL CONTACT: On matrimonial sites — using age/income filters to find wealthy targets. On dating apps — swiping and messaging at scale. On social media — unsolicited friend requests. (3) TRUST BUILDING (weeks to months): Frequent communication via WhatsApp or Telegram; sharing personal stories; future relationship promises; gift-giving (digital); video calls (using fake backgrounds or morphed videos). (4) ISOLATION: Scammer gradually discourages real-world relationships and contacts, creating emotional dependency. (5) FINANCIAL REQUEST (The Ask): A fabricated emergency is introduced — medical crisis, customs fee for stranded gifts, business investment gone wrong, or an "amazing investment opportunity." Initial asks are small to test compliance. (6) ESCALATION: Subsequent requests grow larger. The pig butchering variant introduces a "trading platform" where fabricated gains encourage larger investments. (7) DENIAL/DISAPPEARANCE: Withdrawal requests are denied ("pay tax first," "account frozen") until the victim realizes the fraud. Scammer disappears.

**Questions This Chunk Answers:**
- How do romance scammers build trust?
- Why do romance scammers always have emergencies?
- How long does a romance scam take?
- How do pig butchering scams escalate?

**Embedding Priority:** HIGH  
**Tags:** romance-attack-lifecycle, pig-butchering, trust-building, isolation, financial-extraction

---

### KO-ROMANCE-003
**Chunk ID:** KO-ROMANCE-003  
**Parent Topic:** Social Engineering  
**Subtopic:** Romance Scam  
**Title:** Romance Scam — Psychological Manipulation and Emotional Impact  
**Chunk Number:** 3  
**Total Chunks:** 6  
**Source Documents:** 02_Romance_Scam.pdf, cert-in.pdf  
**Source Authority:** Curated Typology (Tier 2), CERT-In (Tier 1)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Deep analysis of the psychological manipulation techniques in romance scams and the profound dual trauma — financial and emotional — experienced by victims.

**Detailed Context:** Romance scams are psychologically unique because they exploit the most fundamental human need: connection and love. The manipulation operates on multiple layers: (1) LOVE BOMBING: An intense, overwhelming barrage of affection, compliments, and attention in the early stages that overwhelms critical thinking and creates a powerful sense of emotional debt. (2) RECIPROCITY EXPLOITATION: Having invested enormous emotional energy in the victim, the scammer activates the reciprocity principle — "I have given you so much love and attention; now I need your help." (3) SUNK COST TRAP: Victims who have invested months of emotional energy, shared private information, or made initial payments feel compelled to continue to justify past actions — "if I stop now, it was all for nothing." (4) ISOLATION: The scammer ensures the victim's primary emotional support comes from them alone, eliminating the influence of friends and family who might recognize the scam. (5) DUAL TRAUMA: Unlike financial fraud alone, romance scam victims experience a unique grief — the simultaneous loss of a relationship they believed was real AND financial resources. This dual trauma causes extreme shame, leading to significant underreporting. The CERT-In handbook classifies emotional manipulation into four categories: Authority & Trust, Fear & Intimidation, Urgency & Scarcity, and Hope & Excitement — romance scams exploit primarily Hope & Excitement.

**Questions This Chunk Answers:**
- Why do people fall for romance scams?
- How does love bombing work in scams?
- Why do romance scam victims continue paying even when suspicious?
- What is the emotional impact of a romance scam?

**Embedding Priority:** HIGH  
**Tags:** psychology, love-bombing, sunk-cost, dual-trauma, emotional-manipulation, CERT-In

---

### KO-ROMANCE-004
**Chunk ID:** KO-ROMANCE-004  
**Parent Topic:** Social Engineering  
**Subtopic:** Romance Scam  
**Title:** Romance Scam — Detection Signals and Red Flags  
**Chunk Number:** 4  
**Total Chunks:** 6  
**Source Documents:** 02_Romance_Scam.pdf, CybercrimeInformation-130.pdf, ADVISORY-Matriminy Scam.pdf  
**Source Authority:** Curated Typology, I4C, NCTAU  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Definitive detection signals and red flags to identify an online romance partner as a potential scammer.

**Detection Signals (Ranked by Confidence):**
- CRITICAL: Person refuses to video call or meet in person despite long relationship
- CRITICAL: Person asks for money before you have met in person
- CRITICAL: Person insists on secrecy about the relationship
- HIGH: Person claims to be overseas (military, oil rig, doctor in war zone)
- HIGH: Reverse image search reveals stolen photos
- HIGH: Relationship moves extremely fast (love declarations within days)
- HIGH: Introduces an "investment opportunity" in the relationship
- HIGH: Fabricated emergency requiring urgent financial help
- MEDIUM: Inconsistent personal details or vague backstory
- MEDIUM: Requests to move from dating platform to private messaging immediately
- MEDIUM: Video call shows background that looks staged or pre-recorded

**Red Flags (Per I4C Advisory):**
- Photos look professional (model quality) — do a reverse image search
- Contact made on matrimonial site shows interest in financial status early
- Claims of overseas posting (Army, offshore oil rig, medical missions)
- Gifts or packages "sent" that require customs payment
- Investment platform introduced by new romantic partner shows guaranteed returns

**Questions This Chunk Answers:**
- How do I know if my online partner is a scammer?
- What are warning signs of a romance scam on Tinder or matrimonial sites?
- How do I check if profile photos are stolen?
- Is it normal for someone to refuse video calls?

**Embedding Priority:** HIGH  
**Tags:** romance-detection, red-flags, catfishing, reverse-image-search, warning-signs, I4C

---

### KO-ROMANCE-005
**Chunk ID:** KO-ROMANCE-005  
**Parent Topic:** Social Engineering  
**Subtopic:** Romance Scam  
**Title:** Romance Scam — Prevention Framework  
**Chunk Number:** 5  
**Total Chunks:** 6  
**Source Documents:** 02_Romance_Scam.pdf, ADVISORY-Matriminy Scam.pdf, CybercrimeInformation-130.pdf  
**Source Authority:** Curated Typology, NCTAU, I4C  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Comprehensive prevention framework for individuals and platforms to reduce romance scam victimization.

**Prevention Steps (Individual):**
1. Never send money to someone you have not met in person — regardless of how long the online relationship
2. Always verify profile photos using reverse image search (Google Images, TinEye)
3. Video call early in the relationship — and watch for inconsistencies
4. Share relationship developments with a trusted friend or family member
5. Be skeptical of any investment opportunity introduced by a romantic interest
6. Do not share intimate photos — they can be used for sextortion
7. Protect financial information — never share bank details with unverified individuals
8. Avoid investing in platforms introduced by romantic partners without independent SEBI verification

**Prevention Steps (Platform):**
1. Implement visible warnings on money transfer features in dating apps
2. Train moderation teams to detect fake profiles
3. Provide reverse image search integration
4. Display relationship duration before money requests
5. Create in-app resources for reporting suspected romance fraud

**Official Guidance:** Women Helpline (181) if blackmail or harassment accompanies romance scam. NCRP / 1930 for financial fraud.

**Questions This Chunk Answers:**
- How can I protect myself from romance scams?
- Should I meet someone before sending money?
- How do I verify if someone is real on a dating site?
- What should I do if someone from a dating site asks for money?

**Embedding Priority:** HIGH  
**Tags:** romance-prevention, verification, reverse-image, sextortion, I4C, NCTAU

---

### KO-ROMANCE-006
**Chunk ID:** KO-ROMANCE-006  
**Parent Topic:** Social Engineering  
**Subtopic:** Romance Scam  
**Title:** Romance Scam — Recovery and Support Resources  
**Chunk Number:** 6  
**Total Chunks:** 6  
**Source Documents:** 02_Romance_Scam.pdf, cert-in.pdf  
**Source Authority:** Curated Typology, CERT-In  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Recovery steps for romance scam victims, including financial recovery, emotional support, and reporting channels.

**Recovery Steps:**
1. STOP ALL CONTACT with the scammer immediately
2. DO NOT send more money regardless of promises or threats
3. GATHER EVIDENCE: Save all chat logs, transaction records, photos, and profiles
4. CONTACT YOUR BANK: Report the fraud; request transaction reversal for recent transfers
5. REPORT TO 1930 (National Cyber Crime Helpline)
6. FILE ON CYBERCRIME.GOV.IN with complete evidence
7. REPORT TO DATING PLATFORM: Report the fake profile
8. EMOTIONAL SUPPORT: Seek mental health support — dual trauma is real. National Mental Health Helpline: NIMHANS (1800-599-0019)
9. WOMEN HELPLINE: If blackmail or harassment is involved, call 181
10. ALERT FRIENDS AND FAMILY: Let them know so they are not targeted next

**Note on Underreporting:** Romance scam victims often do not report due to shame and embarrassment. The loss of a perceived emotional relationship compounds the trauma. Authorities encourage reporting regardless — each complaint builds the fraud database.

**Questions This Chunk Answers:**
- What should I do if I've been scammed in an online romance?
- Can I get my money back from a romance scam?
- Who do I call if I'm being blackmailed after a romance scam?
- Is there emotional support for romance scam victims?

**Embedding Priority:** HIGH  
**Tags:** romance-recovery, reporting, emotional-support, 1930, cybercrime-portal, CERT-In

---

## KNOWLEDGE DOMAIN 5: INVESTMENT FRAUD

---

### KO-INVEST-001
**Chunk ID:** KO-INVEST-001  
**Parent Topic:** Investment Fraud  
**Subtopic:** Stock Market / Trading Scam  
**Title:** Investment Fraud — Overview and Taxonomy  
**Chunk Number:** 1  
**Total Chunks:** 7  
**Source Documents:** 01_Investment_Scam.pdf, CybercrimeInformation-135.pdf, cert-in.pdf  
**Source Authority:** Curated Typology (Tier 2), I4C (Tier 1), CERT-In (Tier 1)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Comprehensive overview of investment fraud taxonomy in India, covering stock market scams, Ponzi schemes, fake trading apps, cryptocurrency investment fraud, and pig butchering.

**Detailed Context:** Investment fraud encompasses any scheme that lures victims with promises of exceptional financial returns. In the Indian digital context, major variants include: (1) STOCK MARKET SCAM: Fake "trading groups" on Telegram/WhatsApp where "expert analysts" share fabricated tips; victims are guided to download fake trading apps showing artificial profits; withdrawal is blocked until more money is invested. (2) PONZI SCHEME: Early investors receive genuine returns (paid from new investor funds) to create credibility; when recruitment slows, the scheme collapses. (3) FAKE TRADING APP SCAM: Professional-looking apps with fabricated dashboards showing impossible returns (10-30% monthly); CERT-In specifically warns about "fake trading apps" as a distinct category. (4) PIG BUTCHERING (SHA ZHU PAN): Long-term social engineering where a romantic relationship is used to introduce investment fraud. (5) CRYPTO INVESTMENT SCAM: Promised guaranteed returns on cryptocurrency investments; fake staking/liquidity mining platforms. (6) BOILER ROOM OPERATIONS: Call centers with scripts cold-calling targets to push worthless investments. Official guidance from CERT-In: "Verify broker registration with SEBI before investing." RBI's Sachet portal can verify if investment offers are legitimate.

**Keywords:** investment fraud, stock market scam, Ponzi, fake trading app, pig butchering, crypto investment, Telegram trading group, SEBI, boiler room

**Scam Type:** Investment Fraud  
**Fraud Category:** Investment Fraud  
**Attack Stage:** Target Selection → Trust Building → Investment → Exit Scam  
**Attack Vector:** Social media ads, Telegram groups, WhatsApp, cold calls, dating apps  
**Communication Channel:** WhatsApp, Telegram, Phone, Social media  
**Payment Method:** Bank transfer, UPI, Cryptocurrency  

**Psychological Triggers:**
- Greed and desire for high returns (FOMO — Fear of Missing Out)
- Social proof (fabricated testimonials, staged group chats with "success stories")
- Authority bias (fake credentials, SEBI registration claims)
- Urgency (time-limited investment windows)
- Manufactured urgency (fabricated trading "windows")
- Sunk cost (continuing to invest after initial losses to "recover")
- Commitment escalation (recruiting family/friends compounds the trap)

**Victim Profile:**
- Retirees and near-retirees with accessible savings
- Novice/first-time investors
- Diaspora/immigrant communities (affinity fraud)
- Members of tight-knit cultural or religious groups
- Individuals who have experienced financial hardship

**Financial Indicators:**
- Guaranteed returns above 10% monthly (impossible legitimately)
- Pressure to invest larger amounts after initial "profits"
- Withdrawal fees/taxes demanded to access funds
- Crypto or gift cards requested as payment method

**Technical Indicators:**
- Professional dashboard showing fabricated portfolio growth
- AI-generated deepfake celebrity endorsements (unusual in financial ads)
- Typosquat domains mimicking legitimate trading platforms
- Bulletproof hosting for fake trading websites

**Questions This Chunk Answers:**
- How do fake investment scams work?
- What is a Ponzi scheme?
- How do trading scam apps work?
- What are the types of investment fraud in India?
- How do I verify if an investment is legitimate?

**Official Guidance:** 
- Verify broker/investment platform registration with SEBI (SCORES portal)
- Use RBI's Sachet portal to verify investment legitimacy
- Report investment fraud to NCRP/1930

**Related Chunks:** KO-INVEST-002 through 007, KO-CRYPTO-001, KO-ROMANCE-001 (pig butchering overlap)  
**Embedding Priority:** HIGH  
**Tags:** investment-fraud, Ponzi, trading-scam, fake-app, pig-butchering, SEBI, RBI, Sachet, I4C, CERT-In

---

### KO-INVEST-002
**Chunk ID:** KO-INVEST-002  
**Parent Topic:** Investment Fraud  
**Subtopic:** Fake Trading Platform / App  
**Title:** Investment Fraud — Fake Trading App Attack Method  
**Chunk Number:** 2  
**Total Chunks:** 7  
**Source Documents:** 01_Investment_Scam.pdf, cert-in.pdf, iOS-Apple-Malicious-Side-Loading-Advisory.pdf  
**Source Authority:** Curated Typology, CERT-In, NCTAU/I4C  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** How fake trading apps are created, distributed (including via iOS sideloading), and used to trap victims in investment fraud.

**Detailed Context:** Fake trading apps are a sophisticated evolution of investment fraud. Key mechanics: (1) APP DISTRIBUTION: Fraudulent apps are distributed via: social media links claiming to be the official App Store, WhatsApp messages from "investment groups," phishing sites designed to look like Google Play or Apple App Store, and on iOS — via sideloading using malicious configuration/provisioning profiles (I4C Advisory TAU/ADV/009, Jan 2026). (2) PROFESSIONAL INTERFACE: The apps feature professional dashboards showing fabricated portfolio values, realistic-looking charts, fake transaction histories, and impressive "gains" within the first few days to build confidence. (3) THE TRAP: Initial small investments show gains and may allow small withdrawals to prove "legitimacy." Once the victim invests larger sums, withdrawal is blocked with justifications like: "tax clearance required," "your account is under review," "minimum balance requirement not met," or "upgrade fee needed." (4) ESCALATION: Victims are pressured to invest more, often using credit or borrowing from family, to "unlock" their funds. (5) EXIT: Fraudsters disappear with all funds.

**Unique Fact (NCTAU):** iOS fake apps exploit Apple's Developer Enterprise Program via configuration/provisioning profiles — allowing installation outside the App Store with system-level trust granted to malicious developers.

**Questions This Chunk Answers:**
- How do fake trading apps trick people?
- Can fake investment apps be on the official App Store?
- Why can't I withdraw from a trading app?
- How are fake iPhone investment apps installed?

**Embedding Priority:** HIGH  
**Tags:** fake-trading-app, iOS-sideloading, investment-trap, Android, iPhone, I4C, CERT-In

---

### KO-INVEST-003
**Chunk ID:** KO-INVEST-003  
**Parent Topic:** Investment Fraud  
**Subtopic:** Ponzi Scheme  
**Title:** Investment Fraud — Ponzi and Pyramid Schemes  
**Chunk Number:** 3  
**Total Chunks:** 7  
**Source Documents:** 01_Investment_Scam.pdf, CybercrimeInformation-135.pdf  
**Source Authority:** Curated Typology (Tier 2), I4C (Tier 1)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Mechanics and detection of Ponzi and pyramid schemes, including their digital evolution via fake earning websites and apps.

**Detailed Context:** Ponzi schemes operate by paying existing investors returns generated from new investor funds — rather than from genuine investment profits. Key characteristics: (1) EARLY RETURNS: Initial investors receive genuine returns (funded by new entrants) to build testimonials and referrals. (2) PYRAMID STRUCTURE: Victims are encouraged to recruit others, earning commissions for bringing new money in. (3) DIGITAL EVOLUTION: Modern Ponzi schemes use fake earning websites and apps with dashboards showing "virtual earnings" that are never withdrawable. The I4C CybercrimeInformation-135 advisory specifically documents fraudsters exploiting unapproved payment gateways (Razorpay, UPI) to make the scheme appear legitimate. The WhatsApp MLM Mule scheme (NCTAU TAU/ADV/005) uses a 3-tier commission structure (10% direct, 5% secondary, 2% tertiary) to create a digital pyramid. Victims are shown growing virtual balance dashboards but face escalating demands for "withdrawal fees," "taxes," or "KYC upgrades" when trying to access funds.

**Unique Fact (I4C):** Fraudsters are exploiting loopholes in unapproved payment gateways and masking transactions behind Razorpay and UPI interfaces to appear legitimate.

**Questions This Chunk Answers:**
- How does a Ponzi scheme work?
- How do pyramid schemes operate online?
- Why does my earning dashboard show profits but I cannot withdraw?
- How are online earning scams structured?

**Embedding Priority:** MEDIUM  
**Tags:** Ponzi, pyramid-scheme, fake-earnings, UPI-fraud, WhatsApp-MLM, I4C

---

### KO-INVEST-004
**Chunk ID:** KO-INVEST-004  
**Parent Topic:** Investment Fraud  
**Subtopic:** Investment Fraud Psychology  
**Title:** Investment Fraud — Psychological Triggers and Victim Profiling  
**Chunk Number:** 4  
**Total Chunks:** 7  
**Source Documents:** 01_Investment_Scam.pdf, cert-in.pdf  
**Source Authority:** Curated Typology (Tier 2), CERT-In (Tier 1)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Deep analysis of the psychological triggers exploited by investment fraudsters, including FOMO, authority bias, social proof fabrication, and affinity fraud.

**Detailed Context:** Investment fraud exploits a distinct set of psychological vulnerabilities: (1) FOMO (Fear of Missing Out): Scammers create artificial scarcity — "investment window closes in 24 hours," "only 10 spots left." FOMO overrides due diligence. (2) SOCIAL PROOF FABRICATION: Fake WhatsApp/Telegram group chats showing dozens of "members" sharing their profit screenshots create a manufactured consensus that the scheme works. (3) AUTHORITY BIAS: Fake credentials (SEBI registration numbers, industry awards), celebrity endorsements (often deepfake AI-generated), and official-looking documents create false legitimacy. (4) AFFINITY FRAUD: Scams target specific communities (religious groups, alumni networks, cultural diaspora) using a trusted member as the entry point. The victim's community trust is weaponized against them. (5) COMMITMENT ESCALATION: After initial success, victims recruit family and friends. Having done so, they become psychologically resistant to evidence of fraud (cognitive dissonance — "it can't be a scam because I brought my brother in"). (6) SUNK COST FALLACY: Having invested significant money, victims continue to pay "unlock fees" rather than acknowledge total loss.

**Questions This Chunk Answers:**
- Why do intelligent people fall for investment scams?
- What is affinity fraud?
- How do scammers use fake reviews to trick investors?
- Why do investment fraud victims recruit their families?

**Embedding Priority:** MEDIUM  
**Tags:** FOMO, affinity-fraud, social-proof, authority-bias, psychology, investment-fraud

---

### KO-INVEST-005
**Chunk ID:** KO-INVEST-005  
**Parent Topic:** Investment Fraud  
**Subtopic:** CAPTCHA / Task Fraud  
**Title:** Employment / Task Fraud — CAPTCHA Filling and Micro-Task Scams  
**Chunk Number:** 5  
**Total Chunks:** 7  
**Source Documents:** ADVISORY TAU-ADV-004_Captcha Filling Fraud_08.04.2025.pdf, CybercrimeInformation-135.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** April 8, 2025  
**Trust Score:** 10/10  

**Summary:** CAPTCHA filling fraud and task-based scams that lure victims with fake part-time income promises, advance registration fees, and fake earning dashboards.

**Detailed Context:** CAPTCHA filling fraud (documented in NCTAU Advisory TAU/ADV/004) is a rising employment fraud variant targeting individuals seeking part-time or work-from-home income. The attack lifecycle: (1) LURE: Fraudsters advertise on social media, job portals, messaging platforms with promises of ₹500-2000 per hour for solving simple CAPTCHAs or completing micro-tasks (liking videos, reviewing products). (2) REGISTRATION: Victims are directed to a fake CAPTCHA-solving platform and asked to pay registration/training fees. Fabricated agreements and work contracts are presented to create false legitimacy. (3) TASK PHASE: Victims complete tasks under strict deadlines and see "earnings" accumulating in their dashboard. (4) PAYOUT DENIAL: When victims attempt to withdraw, they are denied payout on various pretexts — "insufficient tasks completed," "account verification pending," "processing tax must be paid first." (5) FEE ESCALATION: Additional demands follow — "withdrawal tax," "account upgrade fee," "KYC verification fee" — each time promised that the full earnings plus the fee will be returned. The NCTAU advisory notes a unique intelligence: fraudsters present fabricated legal agreements during registration to create an appearance of legitimacy.

**Unique Fact (NCTAU):** Fabricated agreements/contracts are presented during scam registration to create false legal legitimacy and overcome victim skepticism.

**Questions This Chunk Answers:**
- Are CAPTCHA filling jobs real?
- How does a task-based scam work?
- Can I earn money filling CAPTCHAs online?
- Why can't I withdraw my CAPTCHA earnings?
- What are the red flags of fake work-from-home jobs?

**Embedding Priority:** HIGH  
**Tags:** CAPTCHA-fraud, task-scam, work-from-home, micro-task, employment-fraud, I4C, NCTAU

---

### KO-INVEST-006
**Chunk ID:** KO-INVEST-006  
**Parent Topic:** Investment Fraud  
**Subtopic:** Investment Fraud Detection  
**Title:** Investment Fraud — Detection Signals and Red Flags  
**Chunk Number:** 6  
**Total Chunks:** 7  
**Source Documents:** 01_Investment_Scam.pdf, cert-in.pdf, CybercrimeInformation-135.pdf  
**Source Authority:** Curated Typology, CERT-In, I4C  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Definitive red flags and detection signals for identifying investment fraud schemes.

**Detection Signals (Ranked by Confidence):**
- CRITICAL: Guaranteed or fixed high returns (10%+ monthly)
- CRITICAL: Inability to withdraw funds without paying additional fees
- CRITICAL: Request for payment via cryptocurrency or gift cards
- HIGH: Pressure to recruit family or friends into the scheme
- HIGH: Investment platform not registered with SEBI
- HIGH: Platform introduced by a romantic partner or unknown social contact
- HIGH: Withdrawal requests met with new excuses each time
- HIGH: Fake WhatsApp group showing fabricated profit screenshots
- MEDIUM: Dashboard shows returns but no verifiable transaction records
- MEDIUM: Pressure to act within 24-48 hours ("limited window")
- MEDIUM: Unverifiable celebrity or influencer endorsements

**Official Guidance:** 
- Check SEBI registration: sebi.gov.in/registration
- Check RBI Sachet portal: rbi.org.in/sachet for unauthorized deposit takers
- Report investment fraud: 1930 or cybercrime.gov.in

**Questions This Chunk Answers:**
- How do I know if an investment is a scam?
- What return rate should make me suspicious?
- How do I verify a trading platform is registered with SEBI?
- What are red flags of fake investment groups on WhatsApp?

**Embedding Priority:** HIGH  
**Tags:** investment-detection, SEBI, red-flags, fake-returns, withdrawal-fraud, RBI-Sachet

---

### KO-INVEST-007
**Chunk ID:** KO-INVEST-007  
**Parent Topic:** Investment Fraud  
**Subtopic:** Investment Fraud Prevention and Recovery  
**Title:** Investment Fraud — Prevention Framework and Recovery Steps  
**Chunk Number:** 7  
**Total Chunks:** 7  
**Source Documents:** 01_Investment_Scam.pdf, cert-in.pdf  
**Source Authority:** Curated Typology, CERT-In  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Official prevention and recovery guidance for investment fraud victims.

**Prevention Steps:**
1. Verify all investment platforms with SEBI before investing
2. Use the RBI Sachet portal to check if an entity is authorized to collect deposits
3. Be extremely skeptical of guaranteed high returns
4. Never invest based on social media referrals without independent research
5. Apply the "too good to be true" test consistently
6. Do not invest in platforms introduced by romantic partners online
7. Set personal limits — never invest more than you can afford to lose in any unverified scheme
8. Share investment decisions with a trusted financial advisor

**Recovery Steps:**
1. Cease all further payments immediately
2. Contact your bank to block and reverse recent transfers
3. Report to 1930 (National Cyber Crime Helpline) — triggers CFCFRMS account freeze
4. File complaint on cybercrime.gov.in with all evidence
5. File police complaint / FIR
6. Contact SEBI SCORES if fraud involves a registered entity
7. Seek financial counseling — many victims need debt management support post-fraud
8. Mental health support if needed

**Questions This Chunk Answers:**
- How do I check if an investment app is registered?
- What should I do if I've been scammed in an investment scheme?
- How do I report a fake trading platform?
- Can I recover money lost to an investment scam?

**Embedding Priority:** HIGH  
**Tags:** investment-prevention, SEBI, recovery, 1930, cybercrime-portal, CERT-In

---

## KNOWLEDGE DOMAIN 6: JOB FRAUD / EMPLOYMENT SCAM

---

### KO-JOB-001
**Chunk ID:** KO-JOB-001  
**Parent Topic:** Employment Fraud  
**Subtopic:** Fake Job Offer Scam  
**Title:** Job Offer Scam — Overview and Variants  
**Chunk Number:** 1  
**Total Chunks:** 6  
**Source Documents:** Advisory_on_Job_Scam_dated_31_May_2024.pdf, FraudsterssendingFakeJobOfferSMSstoperpetrateCybercrime.pdf, 04_Job_Offer_Scam.pdf, CybercrimeInformation-135.pdf  
**Source Authority:** Embassy of India (Tier 1), I4C (Tier 1), Curated Typology (Tier 2)  
**Authority Level:** Tier 1 primary  
**Trust Score:** 10/10  

**Summary:** Complete overview of fake job offer scams in India, including domestic variants (SMS job offers, part-time CAPTCHA work, fake recruitment agencies) and international variants (human trafficking via fake overseas job offers).

**Detailed Context:** Job fraud is one of the most prevalent cybercrime categories in India, exploiting the country's competitive employment market. Key variants include: (1) SMS JOB FRAUD: Victims receive SMS claiming a high-paying part-time or work-from-home job. The SMS includes a wa.me WhatsApp link. When contacted, victims are asked to register on a fraudulent website and pay a registration fee. (2) FAKE RECRUITMENT AGENCY: Fraudsters pose as HR executives from legitimate companies, conduct fake interviews, and demand "training fees," "equipment deposits," or "security clearance fees" before joining. (3) LINKEDIN FRAUD: Fake recruiters on LinkedIn approach job seekers with lucrative offers from non-existent companies or misrepresented roles. (4) PART-TIME EARNING PLATFORM: Task-based scams (CAPTCHA, video likes, product reviews) as detailed in KO-INVEST-005. (5) MONEY MULE RECRUITMENT: Victims are recruited as "payment processors" or "financial managers" — unknowingly becoming money mules for criminal networks. (6) INTERNATIONAL / TRAFFICKING: Embassy of India (Yangon) advisory documents trafficked individuals lured to Myanmar's Myawaddy region via fake overseas job offers; forced to operate fraud call centers.

**Unique Facts:**
1. Embassy Advisory: Specific trafficking hotspot identified — Myawaddy region (Myanmar-Thailand border) and Hpa Lu area
2. Curated Typology: A growing subset of job fraud uses victims as unwitting money mules — they "receive and forward" stolen funds
3. SMS Job Fraud: Fraudsters use WhatsApp wa.me links in SMS so victims contact them without saving the suspicious number

**Questions This Chunk Answers:**
- How do fake job scams work?
- Is an SMS offering a high-paying job real?
- How do criminals use LinkedIn for job scams?
- Are there real risks of being trafficked via fake job offers?
- What is a money mule in the context of job fraud?

**Related Chunks:** KO-JOB-002 through 006, KO-INVEST-005 (CAPTCHA), KO-MULE-001  
**Embedding Priority:** HIGH  
**Tags:** job-fraud, fake-job, SMS-job-offer, LinkedIn-fraud, money-mule, human-trafficking, Embassy, I4C

---

### KO-JOB-002
**Chunk ID:** KO-JOB-002  
**Parent Topic:** Employment Fraud  
**Subtopic:** Human Trafficking via Fake Jobs  
**Title:** Job Fraud — Human Trafficking and International Job Rackets  
**Chunk Number:** 2  
**Total Chunks:** 6  
**Source Documents:** Advisory_on_Job_Scam_dated_31_May_2024.pdf  
**Source Authority:** Embassy of India, Yangon (Government — Tier 1)  
**Authority Level:** Tier 1  
**Publication Date:** 31 May 2024  
**Trust Score:** 10/10  

**Summary:** Official Embassy of India advisory about Indian nationals being lured via fake job offers and trafficked to Myanmar, where they are forced to work in fraud call centers.

**Detailed Context:** The Embassy of India (Yangon) issued a formal advisory on 31 May 2024 documenting a serious pattern: International crime syndicates operating in Myanmar's border regions recruit Indian nationals through fraudulent job offers on social media and through unverified recruitment channels. Victims are promised lucrative jobs in data entry, customer service, or IT — typically in Southeast Asia. The actual journey: India → Malaysia or UAE (transit) → Thailand → illegal crossing into Myanmar. Once in Myanmar, victims find themselves in controlled compounds in the Myawaddy region (border with Thailand) or the newly identified Hpa Lu area, forced to operate cybercrime call centers. These compounds use victims to conduct online scams (investment fraud, romance scams, pig butchering) targeting victims in India and globally. The advisory specifically identifies: (1) Myawaddy region (primary hotspot), (2) Hpa Lu area — south of Myawaddy town (emerging location). For assistance: Embassy of India, Yangon: cons.yangon@mea.gov.in | +9595419602 (WhatsApp/Viber/Signal available).

**Unique Fact:** The specific geographical hotspots (Myawaddy, Hpa Lu) and the Myanmar border trafficking route are documented exclusively in this government advisory.

**Questions This Chunk Answers:**
- Are Indians being trafficked via fake job offers?
- Where are Indian job trafficking victims taken?
- What are fraud call centers in Myanmar?
- How do I contact the Indian Embassy if stuck in Myanmar?
- How do I verify a foreign job offer is legitimate?

**Official Guidance:** Embassy of India, Yangon: cons.yangon@mea.gov.in | WhatsApp: +9595419602

**Embedding Priority:** MEDIUM  
**Tags:** human-trafficking, Myanmar, job-fraud, fraud-call-center, Embassy, Myawaddy

---

### KO-JOB-003
**Chunk ID:** KO-JOB-003  
**Parent Topic:** Employment Fraud  
**Subtopic:** Job Offer Detection  
**Title:** Job Offer Scam — Detection Signals and Red Flags  
**Chunk Number:** 3  
**Total Chunks:** 6  
**Source Documents:** 04_Job_Offer_Scam.pdf, FraudsterssendingFakeJobOfferSMSstoperpetrateCybercrime.pdf  
**Source Authority:** Curated Typology (Tier 2), I4C (Tier 1)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Detection Signals (Ranked):**
- CRITICAL: Job offered without an interview or formal screening process
- CRITICAL: Employer asks for upfront fees (training, equipment, security deposit, visa)
- CRITICAL: Employer asks for bank account details before employment begins
- HIGH: Unrealistic salary for minimal qualifications or effort
- HIGH: Job found via unsolicited SMS, WhatsApp, or social media
- HIGH: Company cannot be found on official business registries
- HIGH: Corporate email from generic domain (Gmail, Yahoo) despite claiming to be large company
- MEDIUM: Rapid hiring decision (within hours or days)
- MEDIUM: Role description is vague or changes frequently
- MEDIUM: Employer requests crypto payment for any fees

**Questions This Chunk Answers:**
- How do I know if a job offer is fake?
- What questions should a real employer ask?
- Is an interview-free job offer safe?
- Should a job require upfront payment?

**Embedding Priority:** HIGH  
**Tags:** job-fraud-detection, red-flags, upfront-fee, SMS-job, I4C

---

### KO-JOB-004
**Chunk ID:** KO-JOB-004  
**Parent Topic:** Employment Fraud  
**Subtopic:** Money Mule Recruitment  
**Title:** Job Fraud — Money Mule Recruitment via Fake Jobs  
**Chunk Number:** 4  
**Total Chunks:** 6  
**Source Documents:** 04_Job_Offer_Scam.pdf, Mule Whatsapp V1.4.pdf  
**Source Authority:** Curated Typology (Tier 2), NCTAU/I4C (Tier 1)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** How legitimate-seeming job offers are used to recruit unwitting individuals as money mules for criminal fraud networks.

**Detailed Context:** A particularly dangerous variant of job fraud does not steal money FROM the victim but instead recruits them as unwitting money mules — individuals who receive and forward stolen funds. The mechanism: (1) Victim is "hired" as a "payment processor," "financial manager," or "transaction specialist." (2) They are instructed to receive funds into their personal bank account and forward to another account, keeping a commission. (3) The funds they receive are proceeds of other crimes (investment fraud, romance scams). (4) When law enforcement investigates, the victim's bank account is the traceable endpoint — leading to the victim's arrest rather than the actual perpetrators. The NCTAU advisory TAU/ADV/005 documents a specific WhatsApp account renting scheme where users are paid to link their WhatsApp accounts via a QR code, turning their accounts into tools for fraud communication with a 3-tier MLM commission structure (10% direct, 5% secondary, 2% tertiary).

**Unique Fact (NCTAU):** A 3-tier MLM commission structure (10%/5%/2%) is used specifically to incentivize WhatsApp account renting and mule recruitment via Meta ads.

**Questions This Chunk Answers:**
- What is a money mule?
- Can I get arrested for receiving money into my account for a job?
- How do criminals recruit money mules?
- Is renting my WhatsApp account for money legal?
- What are the risks of forwarding payments as a job task?

**Embedding Priority:** MEDIUM  
**Tags:** money-mule, WhatsApp-mule, MLM-fraud, NCTAU, employment-fraud, criminal-liability

---

### KO-JOB-005
**Chunk ID:** KO-JOB-005  
**Parent Topic:** Employment Fraud  
**Subtopic:** Job Fraud Prevention  
**Title:** Job Offer Scam — Prevention Framework  
**Chunk Number:** 5  
**Total Chunks:** 6  
**Source Documents:** 04_Job_Offer_Scam.pdf, Advisory_on_Job_Scam.pdf, cert-in.pdf  
**Source Authority:** Curated Typology, Embassy, CERT-In  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Prevention Steps:**
1. Verify job postings directly on the official company careers page
2. Apply only through reputable, verified platforms
3. Legitimate employers NEVER charge fees for training, equipment, or visa processing
4. Research the company: Google "[Company Name] + scam/complaint"
5. For overseas jobs: verify employer through the Indian Embassy of the destination country
6. Never provide bank account details before a formal employment contract is signed
7. Be suspicious of no-interview rapid hiring
8. Do not accept tasks involving receiving and forwarding money
9. Do not rent or share your WhatsApp account for any monetary incentive
10. Report suspicious recruitment via 1930 or cybercrime.gov.in

**Official Guidance (CERT-In):** "Avoid jobs with no interview or qualifications requirement, rapid hiring, and companies that ask for upfront fees."

**Questions This Chunk Answers:**
- How do I verify a job offer is legitimate?
- Should I verify a company before accepting a job?
- How do I report a fake job advertisement?
- Is it safe to register on an online job platform?

**Embedding Priority:** HIGH  
**Tags:** job-prevention, SEBI, CERT-In, Embassy, verification, I4C

---

### KO-JOB-006
**Chunk ID:** KO-JOB-006  
**Parent Topic:** Employment Fraud  
**Subtopic:** Job Fraud Recovery  
**Title:** Job Offer Scam — Recovery Steps  
**Chunk Number:** 6  
**Total Chunks:** 6  
**Source Documents:** 04_Job_Offer_Scam.pdf, cert-in.pdf  
**Source Authority:** Curated Typology, CERT-In  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Recovery Steps:**
1. Cancel any pending payments immediately
2. If fees were paid — contact your bank for reversal/dispute
3. If bank account details were shared — monitor for unauthorized transactions; consider changing account number
4. If national ID (Aadhaar, PAN) was shared — alert credit agencies (CIBIL, Equifax) for fraud monitoring
5. Report the fake job listing to the platform
6. Report to 1930 and cybercrime.gov.in
7. File FIR at nearest police station
8. If you were recruited as money mule — stop immediately, consult a lawyer, and report to police proactively to protect yourself

**Warning for Mule Victims:** If you have unknowingly acted as a money mule, immediately cease activity and consult a legal professional before approaching authorities — acting proactively demonstrates good faith.

**Questions This Chunk Answers:**
- What do I do after falling for a fake job scam?
- What happens if I shared my Aadhaar for a fake job?
- How do I report a fake job advertisement?
- Am I in legal trouble if I was a money mule?

**Embedding Priority:** MEDIUM  
**Tags:** job-recovery, money-mule, Aadhaar-fraud, 1930, reporting, CERT-In

---

## KNOWLEDGE DOMAIN 7: PHISHING (GENERAL) AND SMISHING

---

### KO-PHISH-001
**Chunk ID:** KO-PHISH-001  
**Parent Topic:** Phishing & Smishing  
**Subtopic:** Email Phishing  
**Title:** Phishing — Overview: Email, SMS, and Search Engine Variants  
**Chunk Number:** 1  
**Total Chunks:** 6  
**Source Documents:** cert-in.pdf, BankingTrojans.pdf, CybercrimeInformation-142.pdf, CybercrimeInformation-131.pdf  
**Source Authority:** CERT-In (Tier 1), I4C (Tier 1)  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Comprehensive overview of phishing, smishing, and search engine phishing variants — including the COVID/Omicron test phishing campaign, fake restaurant websites, and the complete CERT-In framework for recognizing phishing.

**Detailed Context:** Phishing is the fraudulent attempt to obtain sensitive information by disguising as a trustworthy entity. The Indian cybercrime landscape features several phishing variants: (1) EMAIL PHISHING: Fraudulent emails impersonating banks, government agencies, e-commerce platforms, or health institutions — asking for credentials, financial details, or malware download. (2) SMISHING (SMS Phishing): Fraudulent SMS with malicious links or fake helpline numbers. Key themes include: electricity bill threats, parcel delivery issues, KYC expiry warnings, bank account freeze alerts. (3) SEARCH ENGINE PHISHING (SEO Poisoning): Fake websites ranked at the top of Google for service-related queries (see KO-SEO-001). (4) HEALTH CRISIS PHISHING: During the COVID-19 Omicron wave, fraudsters sent emails from "government health services" offering free Omicron PCR tests — collecting PII and banking details via a micro-transaction (I4C, Dec 2021). (5) FAKE E-COMMERCE: Fraudulent restaurant/food delivery websites collecting card details (I4C, Aug 2021). The CERT-In Digital Safety Compass handbook identifies phishing as a primary threat and recommends: always expand shortened URLs before clicking; check for HTTPS; verify sender email domain; never install APKs from WhatsApp.

**Keywords:** phishing, smishing, email phishing, COVID phishing, Omicron scam, fake website, HTTPS, URL verification, CERT-In

**Scam Type:** Phishing  
**Attack Vector:** Email, SMS, Search engine, Social media  
**Communication Channel:** Email, SMS, WhatsApp  
**Technology Used:** Phishing websites, spoofed email headers, URL shorteners  

**Psychological Triggers:**
- Fear (account suspended, legal action, health crisis)
- Urgency (limited time to act)
- Authority (government agency, bank)
- Hope (free service, prize)

**Detection Signals:**
- Email sender domain doesn't match official company domain
- URL uses HTTP instead of HTTPS
- Link is a shortened URL (bit.ly, tinyurl) — expand before clicking
- Message creates extreme urgency or fear
- Micro-payment demanded for a "free" government service
- QR code in email leading to an unfamiliar URL

**Prevention Steps:**
1. Check the sender's email address domain carefully
2. Always verify URLs — ensure HTTPS before entering any information
3. Expand shortened URLs using tools like checkshorturl.com before clicking
4. Never download APK files from WhatsApp or email
5. Contact institutions directly (not via provided links/numbers) to verify messages
6. Use domain age check tools (WHOIS) to verify new websites

**Official Guidance:** CERT-In: Report incidents to incident@cert-in.org.in and cybercrime.gov.in

**Questions This Chunk Answers:**
- How does phishing work?
- How do I recognize a phishing email?
- Is an SMS from my bank asking me to update KYC real?
- Can a link in a message install malware?
- What does HTTPS mean and why is it important?

**Related Chunks:** KO-PHISH-002 through 006, KO-SEO-001, KO-QR-001  
**Embedding Priority:** HIGH  
**Tags:** phishing, smishing, email-phishing, COVID-phishing, HTTPS, CERT-In, I4C, URL-verification

---

### KO-PHISH-002
**Chunk ID:** KO-PHISH-002  
**Parent Topic:** Phishing & Smishing  
**Subtopic:** iPhone / iCloud Phishing  
**Title:** Phishing — iPhone Theft + iCloud Credential Harvesting (Hybrid Cybercrime)  
**Chunk Number:** 2  
**Total Chunks:** 6  
**Source Documents:** Apple iPhone Phishing Link Advisory.pdf (TAU/ADV/015)  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** May 5, 2026  
**Trust Score:** 10/10  

**Summary:** A novel "hybrid cybercrime" — physical iPhone theft followed by digital iCloud credential phishing to bypass Activation Lock and resell the device.

**Detailed Context:** NCTAU Advisory TAU/ADV/015 documents a sophisticated hybrid attack combining physical crime with digital fraud: (1) PHYSICAL THEFT: An iPhone is stolen. The thief cannot use the device without the Apple ID credentials due to Activation Lock. (2) FAKE SMS: The victim receives SMS (often from numeric/international headers) claiming their lost device has been "temporarily switched on" and urging immediate action. (3) PHISHING LINK: The SMS contains a link to a fake website mimicking Apple's Find My iPhone interface, with convincing visual design. (4) CREDENTIAL HARVESTING: The victim, panicked about their expensive lost device, enters their Apple ID, password, 2FA code, and sometimes their CEIR/IMEI blocking credentials. (5) DEVICE UNLOCKING: With stolen Apple ID credentials, the thief removes the device from the victim's account, disables Find My iPhone, and resells the device. The advisory categorizes this as a "hybrid cybercrime" — bridging physical street crime with sophisticated digital credential harvesting — a unique intelligence classification.

**Unique Fact (I4C NCTAU):** This is formally classified as "hybrid cybercrime" — the first documented category combining physical theft with subsequent targeted digital phishing of the theft victim.

**Red Flags:**
- SMS from numeric or international header about your lost device
- SMS claims device is "temporarily switched on" or needs "urgent erasure"
- Link in SMS does not go to apple.com or icloud.com

**Prevention Steps:**
1. If your phone is stolen, use ONLY https://www.icloud.com/find to manage it
2. Never click SMS links from numeric/international headers about lost devices
3. Block lost device via official CEIR portal (ceir.gov.in)
4. Enable 2FA on Apple ID — but never share OTP to anyone
5. Report to cybercrime.gov.in / 1930

**Questions This Chunk Answers:**
- How do thieves unlock a stolen iPhone?
- Is an SMS saying my lost iPhone is turned on real?
- How do I secure my iCloud after phone theft?
- Can someone steal my Apple ID after my phone is stolen?

**Embedding Priority:** HIGH  
**Tags:** iPhone-phishing, iCloud, hybrid-cybercrime, Apple-ID, theft, NCTAU, I4C

---

### KO-PHISH-003
**Chunk ID:** KO-PHISH-003  
**Parent Topic:** Phishing & Smishing  
**Subtopic:** SEO Poisoning / Black Hat SEO  
**Title:** SEO Poisoning — Black Hat SEO and Search Engine Manipulation  
**Chunk Number:** 3  
**Total Chunks:** 6  
**Source Documents:** Advisory-on-Black-Hat-SEO-based-unlawful.pdf, NHAI FASTag Annual Pass Impersonation Scam.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** Dec 2025 (SEO), Feb 2026 (FASTag)  
**Trust Score:** 10/10  

**Summary:** How cybercriminals use Black Hat SEO and paid Google Ads to rank fraudulent websites above legitimate ones, targeting service-seeking users.

**Detailed Context:** SEO poisoning (documented in NCTAU advisories TAU/ADV/008 and TAU/ADV/010) is the manipulation of search engine rankings to place fraudulent websites above legitimate ones for high-intent search queries. Attack mechanics: (1) TARGET IDENTIFICATION: Attackers identify high-value search terms with transactional intent (e.g., "fastag annual pass," "SBI customer care number," "electricity bill payment"). (2) WEBSITE CREATION/MANIPULATION: Either creating professional fake websites or compromising legitimate websites (CMS vulnerabilities, outdated plugins) to inject malicious redirect pages. (3) RANKING: Using paid Google Ads, backlink manipulation, keyword stuffing, and content injection to achieve top ranking. (4) MULE ACCOUNT ROTATION: FASTag-specific variant: fraudulent QR codes on payment pages linked to rotating mule bank accounts to evade financial tracing. (5) RECRUITMENT: NCTAU discovered that Black Hat SEO operations actively recruit skilled developers via LinkedIn with salary offers of ₹3L/month. (6) MOBILE-SPECIFIC TARGETING: Black Hat SEO redirects are configured to activate ONLY on mobile devices to avoid detection by desktop-based monitoring.

**Unique Facts (NCTAU):**
1. Mule bank accounts linked to payment QR codes are rotated periodically to evade financial tracing
2. Black Hat SEO operators actively recruit via LinkedIn at ₹3L/month
3. Malicious redirects are configured specifically for mobile devices to evade desktop monitoring

**Questions This Chunk Answers:**
- Is the top Google search result always safe?
- How do fake websites appear first in Google search?
- How does the FASTag scam use Google ads?
- Can official government sites be hacked to redirect to scam pages?

**Embedding Priority:** HIGH  
**Tags:** SEO-poisoning, Black-Hat-SEO, Google-Ads, FASTag, NHAI, mule-rotation, NCTAU, I4C

---

### KO-PHISH-004
**Chunk ID:** KO-PHISH-004  
**Parent Topic:** Phishing & Smishing  
**Subtopic:** Social Media Phishing  
**Title:** Phishing — Fake Social Media Verification Badge Scam  
**Chunk Number:** 4  
**Total Chunks:** 6  
**Source Documents:** CybercriminalsusingfakeSocialMediaVerificationBadgetostealcredentials.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** August 30, 2022  
**Trust Score:** 10/10  

**Summary:** Fraudsters phish social media credentials by offering to help users get verified (blue tick) badges, collecting both platform login AND associated email passwords.

**Detailed Context:** Fraudsters target social media users seeking the coveted "verified" status badge (blue tick). The attack: (1) Phishing email sent to the email address linked to the target's social media account, offering to help them "apply for verification." (2) Victim clicks the link and is taken to a fake but convincing verification portal. (3) The portal asks for social media login credentials AND the associated email account password — the dual collection ensures the scammer controls both the account and its recovery mechanism. (4) With both credentials, the fraudster fully owns the account and uses it for: financial frauds targeting followers, blackmail (if private content is found), impersonation, and selling verified accounts on the dark web.

**Unique Fact (I4C):** The phishing form specifically asks for BOTH the social media login AND the associated email password — effectively preventing account recovery after takeover.

**Questions This Chunk Answers:**
- How do blue tick verification scams work?
- Is an email offering to help me get verified on Instagram real?
- Can applying for account verification steal my credentials?

**Embedding Priority:** MEDIUM  
**Tags:** social-media-phishing, blue-tick, verification-badge, credential-theft, I4C

---

### KO-PHISH-005
**Chunk ID:** KO-PHISH-005  
**Parent Topic:** Phishing & Smishing  
**Subtopic:** Phishing Prevention  
**Title:** Phishing — Comprehensive Prevention Framework (CERT-In)  
**Chunk Number:** 5  
**Total Chunks:** 6  
**Source Documents:** cert-in.pdf, CybercriminalsusingFakeCustomerCareNumberstodefraudcitizens.pdf  
**Source Authority:** CERT-In  
**Authority Level:** Tier 1  
**Publication Date:** Feb 2025  
**Trust Score:** 10/10  

**Summary:** CERT-In's official comprehensive prevention framework for all phishing and smishing attacks.

**Official CERT-In Prevention Framework:**
1. Do not click links in unsolicited emails or SMS — verify through official channels
2. Expand shortened URLs before clicking (checkshorturl.com, unshorten.it)
3. Always check for HTTPS (padlock icon) on websites entering sensitive information
4. Verify sender email domain — look for subtle misspellings (amaz0n.com, paypa1.com)
5. Check domain age using WHOIS tools — fraudulent domains are usually days old
6. Do not install APK files received via WhatsApp or email
7. Enable 2FA on all accounts
8. Use official apps from official app stores only
9. For any government service — manually type the official .gov.in URL
10. Report phishing to incident@cert-in.org.in and cybercrime.gov.in

**Official Reporting:**
- CERT-In Helpdesk: incident@cert-in.org.in (24/7)
- National Cyber Crime: cybercrime.gov.in / 1930

**Questions This Chunk Answers:**
- What does CERT-In say about phishing prevention?
- How do I check if a website is safe?
- What should I do after clicking a phishing link?
- How do I report a phishing website to Indian authorities?

**Embedding Priority:** HIGH  
**Tags:** CERT-In, phishing-prevention, HTTPS, URL-verification, 2FA, reporting

---

### KO-PHISH-006
**Chunk ID:** KO-PHISH-006  
**Parent Topic:** Phishing & Smishing  
**Subtopic:** Phishing Recovery  
**Title:** Phishing — Recovery Steps After Clicking a Phishing Link  
**Chunk Number:** 6  
**Total Chunks:** 6  
**Source Documents:** cert-in.pdf, 03_Tech_Support_Scam.pdf  
**Source Authority:** CERT-In, Curated Typology  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Immediate and comprehensive recovery steps for individuals who have clicked a phishing link or provided credentials on a phishing site.

**Recovery Steps (Ordered by Priority):**
1. DO NOT PANIC — act methodically
2. DISCONNECT: Disconnect device from internet to prevent ongoing data theft
3. CHANGE PASSWORDS: Immediately change passwords for all accounts accessed via the compromised device — starting with email and banking
4. ENABLE 2FA: Enable 2-factor authentication on all accounts if not already active
5. CONTACT BANK: Call bank fraud helpline immediately to monitor/block suspicious transactions
6. SCAN FOR MALWARE: Run a full antivirus/anti-malware scan
7. CHECK FOR INSTALLED APPS: Review recently installed apps — uninstall anything suspicious
8. MONITOR ACCOUNTS: Monitor all financial accounts for 30 days for unusual activity
9. REPORT: Report the phishing site to cybercrime.gov.in; send to incident@cert-in.org.in
10. CREDIT MONITORING: If Aadhaar/PAN was shared, enable credit monitoring
11. FILE FIR: If financial loss occurred, file FIR at the nearest police station

**Questions This Chunk Answers:**
- What should I do after clicking a phishing link?
- I entered my password on a fake website — what now?
- How do I recover from a phishing attack?
- How do I report a phishing site to CERT-In?

**Embedding Priority:** HIGHEST  
**Tags:** phishing-recovery, password-change, CERT-In, 1930, malware-scan, 2FA

---

## KNOWLEDGE DOMAIN 8: CALLER ID SPOOFING AND VISHING

---

### KO-CALLERID-001
**Chunk ID:** KO-CALLERID-001  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Caller ID Spoofing  
**Title:** Caller ID Spoofing — Overview and Attack Methods  
**Chunk Number:** 1  
**Total Chunks:** 4  
**Source Documents:** CybercriminalsusingCallerIDSpoofingtoperpetrateCybercrime.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** August 31, 2022  
**Trust Score:** 10/10  

**Summary:** How caller ID spoofing works, why it is effective, and the variety of scams it enables.

**Detailed Context:** Caller ID spoofing involves falsifying the information displayed on a recipient's phone — making a call appear to originate from a trusted, familiar, or official number. Fraudsters use specialized services or VoIP technology to display any number they choose. Types of spoofing: (1) OFFICIAL NUMBER SPOOFING: Displaying the actual number of a bank (e.g., 1800-XXXXXX), government agency (TRAI, CBI, police), or utility company. (2) LOCAL NUMBER SPOOFING: Displaying a local area code number to increase answer rates (people are more likely to answer calls that appear local). (3) CONTACT LIST SPOOFING: Displaying a number already saved in the victim's contact list (e.g., appearing as "Dad," "Boss," or "HDFC Bank"). This is the most sophisticated variant — the victim sees a trusted name and has no reason to suspect fraud. The I4C advisory specifically warns that "fraudsters can spoof Caller ID to display as someone already in the victim's personal contact list" — a unique intelligence detail.

**Unique Fact (I4C):** Caller ID can be spoofed to display as a number already saved in the victim's contact list — the victim sees a familiar name.

**Psychological Triggers:** Trust in familiar names/numbers, authority (bank/government), false sense of security, local number preference

**Red Flags:**
- Caller asks for sensitive information (OTP, PIN, CVV, bank account number)
- Caller exhibits extreme urgency or makes threats
- Caller claims to be from a government agency but cannot provide verifiable employee ID
- Call from "contact" asking for money in unusual circumstances without voice verification

**Prevention Steps:**
1. If a "known" contact is asking for sensitive information or money — call them back on the number you have stored to verify
2. Never provide OTP, PIN, or financial details based solely on Caller ID
3. Verify numbers for government agencies independently (official website)
4. Be suspicious of extreme urgency from any caller
5. Use Sanchar Saathi's "Chakshu" to report suspicious calls

**Questions This Chunk Answers:**
- What is caller ID spoofing?
- Can someone make a call appear from my bank?
- How can a call from a saved contact be fake?
- How do I know if a government agency call is real?

**Embedding Priority:** HIGH  
**Tags:** caller-ID-spoofing, vishing, impersonation, bank-call, I4C, Sanchar-Saathi

---

### KO-CALLERID-002
**Chunk ID:** KO-CALLERID-002  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** USSD Call Forwarding  
**Title:** USSD Call Forwarding Scam — Delivery Agent Impersonation  
**Chunk Number:** 2  
**Total Chunks:** 4  
**Source Documents:** Advisory-USSD based account takeover-TAU_ADV_007.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** 04 December 2025  
**Trust Score:** 10/10  

**Summary:** How fraudsters impersonate delivery agents and trick victims into dialing USSD codes that activate call forwarding, redirecting bank OTP calls and WhatsApp/Telegram verification calls to the fraudster.

**Detailed Context:** NCTAU Advisory TAU/ADV/007 documents an ingenious attack using USSD codes. USSD (Unstructured Supplementary Service Data) codes are special phone codes (starting with * and ending with #) that activate carrier services. The attack: (1) Fraudster calls victim impersonating a delivery/courier agent (Flipkart, Amazon, DTDC, Delhivery) regarding a pending delivery. (2) Claims a special code must be dialed to "confirm delivery address" or "reschedule delivery." (3) Victim is instructed to dial *21*[fraudster's number]# (or *61*/#, *67*/#) — this activates unconditional call forwarding to the fraudster's number. (4) All incoming calls — including bank OTP calls and WhatsApp/Telegram account verification voice calls — are redirected to the fraudster. (5) With access to OTP voice calls, fraudster takes over the victim's bank accounts, WhatsApp, and Telegram accounts. 

**Unique Fact (NCTAU):** This attack specifically hijacks VOICE-based OTP verification calls (not just SMS) — making it effective even against users who only receive OTPs via call rather than SMS.

**Recovery:** Dial ##002# immediately — this cancels ALL active call forwarding instantly.

**Questions This Chunk Answers:**
- What is USSD call forwarding fraud?
- How do delivery scams steal my WhatsApp account?
- What do I do if I accidentally dialed *21* for a delivery agent?
- How do I cancel call forwarding on my phone?
- Can call forwarding allow someone to receive my bank OTP?

**Prevention Steps:**
1. NEVER dial USSD codes (*21*, *61*, *67*, etc.) provided by unknown callers
2. If you accidentally dialed such a code — immediately dial ##002# to cancel all forwarding
3. Verify delivery information only through official carrier websites/apps
4. Enable SMS-based OTPs (not voice calls) where possible

**Official Guidance:** Dial ##002# to instantly cancel all active call forwarding.

**Embedding Priority:** HIGH  
**Tags:** USSD, call-forwarding, delivery-scam, OTP-theft, WhatsApp-takeover, NCTAU, ##002#

---

### KO-CALLERID-003
**Chunk ID:** KO-CALLERID-003  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** WhatsApp Account Takeover  
**Title:** WhatsApp Account Takeover — Call Merge Trick and OTP Theft  
**Chunk Number:** 3  
**Total Chunks:** 4  
**Source Documents:** CybercrimeInformation–145.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** January 14, 2022  
**Trust Score:** 10/10  

**Summary:** The "call merge trick" for WhatsApp account takeover — where victims unknowingly patch fraudsters into WhatsApp's automated OTP voice verification call.

**Detailed Context:** I4C Advisory CybercrimeInformation-145 documents a sophisticated but conceptually simple attack: (1) Fraudster calls victim regarding a popular topic (COVID vaccine feedback, election survey). (2) While the victim is on the call, the fraudster simultaneously triggers a WhatsApp account registration on their own device using the victim's number — this initiates an automated WhatsApp OTP voice call to the victim's number. (3) The fraudster asks the victim to "merge" this incoming call for a fabricated reason ("our conference system requires a 3-way call"). (4) The merged call is actually the WhatsApp OTP automated voice call — the fraudster listens to the digits and completes the account takeover. (5) Fraudster intentionally exhausts the OTP limit (multiple failed attempts) to prevent the victim from recovering the account for 12-24 hours. (6) During this window, the fraudster uses the hijacked account to request money from contacts ("I'm hospitalized, please transfer ₹5000"), commit extortion, or spread misinformation.

**Unique Fact (I4C):** Fraudsters deliberately exhaust the OTP retry limit to freeze the victim out of their own account for up to 24 hours, maximizing the fraud window.

**Prevention Steps:**
1. Enable WhatsApp 2-Step Verification (PIN) — Settings > Account > Two-step verification
2. Never merge calls with unknown callers
3. Never share OTP codes to any caller
4. Restrict who can view your WhatsApp profile photo (reduces targeting)

**Recovery Steps:**
1. Wait for the 24-hour OTP cooldown, then re-register your number
2. File complaint with WhatsApp support
3. Alert all contacts via alternate means that your account was compromised
4. Report to 1930 and cybercrime.gov.in

**Questions This Chunk Answers:**
- How do scammers hack WhatsApp accounts?
- What is the call merge trick for WhatsApp takeover?
- How do I protect my WhatsApp from being hacked?
- My WhatsApp was hacked and friends are getting money requests — what do I do?

**Embedding Priority:** HIGH  
**Tags:** WhatsApp-takeover, call-merge, OTP-theft, 2FA, I4C, account-takeover

---

### KO-CALLERID-004
**Chunk ID:** KO-CALLERID-004  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Boss Scam / CEO Fraud  
**Title:** Boss Scam — WhatsApp Session Hijacking and CEO Impersonation  
**Chunk Number:** 4  
**Total Chunks:** 4  
**Source Documents:** ADVISORY-TAU-ADV-0XX-BOSS-newFinal.pdf (TAU/ADV/017)  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** June 22, 2026  
**Trust Score:** 10/10  

**Summary:** Sophisticated Boss/CEO scam using Windows malware to hijack WhatsApp Web sessions and impersonate executives to authorize large financial transfers.

**Detailed Context:** NCTAU Advisory TAU/ADV/017 documents an extremely sophisticated Business Email Compromise (BEC) variant targeting Indian organizations. The attack chain: (1) INITIAL PHISHING: Phishing email or WhatsApp message sent to a senior executive impersonating RBI or another regulator, claiming a regulatory violation requiring urgent remediation. (2) MALWARE DELIVERY: Message contains a .zip file with a malicious .exe and .dll file. When executed on Windows, a Trojan dropper installs. (3) WHATSAPP SESSION HIJACK: The malware captures active WhatsApp Web session tokens, giving the fraudster access to the executive's WhatsApp Web. (4) FINANCIAL FRAUD: Using the hijacked session (appearing as the CEO/CFO), the fraudster messages finance department employees to authorize large transfers immediately. (5) CONTACT LIST MANIPULATION VARIANT: Alternatively, the malware edits the device's contact list — saving a fraudster's number under the name "CEO" or "MD" — so when the fraudster calls from that number, it appears as a trusted executive.

**Unique Fact (NCTAU):** The contact list manipulation variant — saving fraudster numbers as executive names in the victim's phone — is a unique social engineering technique not documented elsewhere.

**Prevention Steps:**
1. Verify ALL urgent financial requests via direct voice call or in-person confirmation
2. Enforce "two-eye principle" for large transfers — no single person should authorize alone
3. Enforce Software Restriction Policies (SRP) — block .exe and .dll execution from user profile directories
4. Regularly audit WhatsApp Linked Devices (Settings > Linked Devices)
5. Train finance staff: no executive will EVER authorize large transfers only via WhatsApp

**Questions This Chunk Answers:**
- What is a Boss Scam?
- How do criminals impersonate the CEO to steal company funds?
- How do I protect my company from CEO fraud?
- Can WhatsApp be hacked to impersonate a senior executive?

**Embedding Priority:** HIGH  
**Tags:** boss-scam, CEO-fraud, BEC, WhatsApp-hijack, Windows-malware, NCTAU, corporate-fraud

---

## KNOWLEDGE DOMAIN 9: MALWARE AND TECHNICAL ATTACKS

---

### KO-MALWARE-001
**Chunk ID:** KO-MALWARE-001  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** Banking Trojans  
**Title:** Banking Trojans — Overview and Technical Analysis  
**Chunk Number:** 1  
**Total Chunks:** 6  
**Source Documents:** BankingTrojans(Malware)stealingconfidentialinformationtodefraudcitizens.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** April 21, 2022  
**Trust Score:** 10/10  

**Summary:** Technical analysis of banking Trojans, their infection vectors, overlay attack mechanics, and specific malware families targeting Indian banking users.

**Detailed Context:** Banking Trojans (also called banking malware) are malicious software specifically designed to steal financial credentials and intercept banking transactions. Technical details: (1) INFECTION VECTORS: Email attachments, phishing links, drive-by downloads, deceptive pop-ups, and apps disguised as legitimate software in official app stores. (2) CONFIGURATION DOWNLOAD: After infection, the Trojan silently downloads a configuration file from a Command and Control (C2) server listing target banking apps. (3) OVERLAY ATTACK: When the victim opens their genuine banking app, the Trojan detects this, alerts the C2 server, and receives a customized fake login page that appears on top of (overlays) the real app. The victim's credentials are captured by the fake overlay. (4) TECHNICAL CAPABILITIES: Rootkits (for persistence), keyloggers (capturing keystrokes), screen readers (capturing displayed information), SMS interception (for OTPs), and heavy code obfuscation. Named malware families: Sharkbot, Escobar, Zbot (Zeus), Trickbot.

**Unique Fact (I4C):** The C2 server receives real-time alerts when the victim opens a banking app and pushes a bank-specific customized overlay page instantly — this dynamic, on-demand overlay delivery is highly sophisticated.

**Named Malware Families:** Sharkbot, Escobar, Zbot, Trickbot

**Technical Indicators:**
- Unexpected login prompts when opening banking apps
- Battery drain or excessive data usage
- Unknown apps in device admin list
- Apps requesting accessibility services unnecessarily

**Questions This Chunk Answers:**
- What is a banking Trojan?
- How does malware steal my banking password?
- What are Sharkbot and Escobar malware?
- How does a fake login screen appear over a real banking app?

**Related Chunks:** KO-MALWARE-002 (Android God Mode), KO-MALWARE-003 (iOS), KO-MALWARE-004 (Browser Extensions)  
**Embedding Priority:** HIGH  
**Tags:** banking-trojan, Sharkbot, Escobar, Zbot, Trickbot, overlay-attack, malware, I4C

---

### KO-MALWARE-002
**Chunk ID:** KO-MALWARE-002  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** Android God Mode Malware  
**Title:** Android God Mode — Accessibility Services Abuse (Indestructible Malware)  
**Chunk Number:** 2  
**Total Chunks:** 6  
**Source Documents:** ADVISORY TAU-ADV-012- Android GOD Mode Advisory.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** March 16, 2026  
**Trust Score:** 10/10  

**Summary:** Technical analysis of Android God Mode malware — a highly persistent banking malware that abuses Accessibility Services, cannot be easily uninstalled, and impersonates legitimate Indian banking apps.

**Detailed Context:** NCTAU Advisory TAU/ADV/012 (March 2026) documents "Android God Mode" — a sophisticated banking malware family exhibiting exceptional persistence. Key characteristics: (1) DROPPER: Delivered via phishing links or WhatsApp, disguised as Google Play Services. Masquerades as legitimate apps: SBI YONO, Jivan Parman Patra, RTO Challan. (2) TECHNICAL EVASION: Uses zero-length base APKs and split DEX files — making standard malware detection ineffective. Designed to reinstall itself from device backups. (3) ACCESSIBILITY ABUSE: Coerces user to enable Accessibility Services (claiming it's required for app functionality). Once enabled, the malware auto-approves all future permission requests without user knowledge. (4) DEVICE CONTROL: Permissions auto-granted: READ_SMS/SEND_SMS (OTP interception), CALL_PHONE (USSD codes), READ_CONTACTS, RECORD_AUDIO, CAMERA. Draws system-level overlays (SYSTEM_ALERT_WINDOW). Sets itself as default launcher. Blocks uninstallation attempts. (5) ANTI-HIBERNATION: Removes launcher icon to hide from user; uses anti-hibernation exemptions to maintain constant background operation.

**Unique Fact (NCTAU):** Uses zero-length base APKs and split DEX files — unprecedented evasion technique making standard AV scanning ineffective. Also designed to reinstall from device backups.

**Recovery Steps (Special):**
1. Boot into Safe Mode (hold power button → hold "Power off" → Boot into Safe Mode)
2. Change default launcher to system launcher in Settings
3. Uninstall malicious apps from Settings > Apps
4. Review Device Administrator apps and revoke permissions
5. Dial ##002# to cancel any active call forwarding
6. Perform Factory Data Reset if malware reappears
7. Report at 1930/NCRP

**Questions This Chunk Answers:**
- What is Android God Mode malware?
- How does malware avoid being uninstalled?
- Can malware read my banking OTPs?
- Why is a fake SBI app asking for Accessibility Services?
- How do I remove Android malware that won't uninstall?

**Embedding Priority:** HIGH  
**Tags:** Android-God-Mode, accessibility-services, banking-malware, SBI, NCTAU, zero-length-APK, persistence

---

### KO-MALWARE-003
**Chunk ID:** KO-MALWARE-003  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** iOS Malicious Sideloading  
**Title:** iOS Sideloading — Malicious Configuration Profile Attack (Apple)  
**Chunk Number:** 3  
**Total Chunks:** 6  
**Source Documents:** iOS-Apple-Malicious-Side-Loading-Advisory.pdf (TAU/ADV/009)  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** January 15, 2026  
**Trust Score:** 10/10  

**Summary:** How fraudsters bypass Apple's App Store security by exploiting Apple's Developer Enterprise Program via malicious Configuration/Provisioning Profiles, enabling sideloading of malicious investment and trading apps onto iPhones.

**Detailed Context:** NCTAU Advisory TAU/ADV/009 documents iOS-specific sideloading attacks using Apple's Configuration/Provisioning Profile system. The Apple Developer Enterprise Program allows organizations to distribute apps internally via profiles — bypassing the App Store. Fraudsters exploit this: (1) Victim sees a social media ad or link for an "exclusive" investment app or trading platform. (2) They are directed to a fake website mimicking the App Store. (3) The website prompts download of a "Configuration/Provisioning Profile" — this is from an unrelated registered developer, not the advertised company. (4) When installed, iOS prompts "Trust [Developer Name]?" — victim clicks Trust. (5) System-level trust is granted to the malicious developer. (6) Malicious investment/trading/betting apps are sideloaded onto the device. (7) These apps steal credentials, banking data, and are used for investment fraud as described in KO-INVEST-002.

**Unique Fact (NCTAU):** Exploitation of Apple's Developer Enterprise Program — a legitimate enterprise distribution mechanism — to grant system-level trust to malicious developers without App Store review.

**Red Flags:**
- Website asking you to download a "Configuration Profile" to install an app
- "Trust this Developer?" prompt for an app not from the App Store
- Investment/trading app received via social media link (not App Store)

**Recovery Steps:**
1. Delete the malicious app immediately
2. Remove the configuration profile: Settings > General > VPN & Device Management > Profile > Remove
3. Report at cybercrime.gov.in / 1930

**Questions This Chunk Answers:**
- How do fake apps get installed on iPhone without the App Store?
- What is an iOS configuration profile and is it safe to install one?
- How do fake investment apps appear on iPhone?
- Why does my iPhone ask to "Trust a Developer" from a website?

**Embedding Priority:** HIGH  
**Tags:** iOS-sideloading, configuration-profile, Apple-Enterprise, iPhone-malware, investment-scam, NCTAU

---

### KO-MALWARE-004
**Chunk ID:** KO-MALWARE-004  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** Malicious Browser Extensions  
**Title:** Malicious Browser Extensions — Adware and Data Theft  
**Chunk Number:** 4  
**Total Chunks:** 6  
**Source Documents:** CybercriminalsusingmaliciousbrowserextensionstoperpetrateCybercrime.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** August 30, 2022  
**Trust Score:** 10/10  

**Summary:** How malicious browser extensions disguised as productivity tools (PDF converters, ad blockers) steal data, generate adware revenue, and persist through registry modification.

**Detailed Context:** I4C documents a persistent threat from malicious browser extensions: (1) DISTRIBUTION: Extensions available on unofficial sources, P2P networks, or pirated software bundles — masquerading as productivity tools (DOC to PDF, PDF Merger, Download Manager). (2) PROFILING: Silently monitor all browsing activity to build interest profiles. (3) ADWARE: Display advertisements aligned with browsing interests; promote affiliate links to generate revenue for fraudsters. (4) REGISTRY PERSISTENCE: Insert Windows registry keys to ensure the extension reinstalls automatically if removed by the user. (5) DATA THEFT: Access form data, saved passwords, credit card details stored in the browser, and web content on pages the user visits. (6) HOME PAGE HIJACKING: Change browser home page to match fraudster's search engine or affiliate landing page.

**Unique Fact (I4C):** Registry key insertion ensures the malicious extension reinstalls automatically — manual removal is insufficient without also removing the registry entry.

**Red Flags:**
- Extension installed from an unofficial source
- Browser home page changed unexpectedly
- Excessive advertisements appearing during normal browsing
- Extension re-installs itself after removal

**Prevention Steps:**
1. Only install browser extensions from official web stores (Chrome Web Store, Firefox Add-ons)
2. Read user reviews and verify developer legitimacy before installing
3. Review all permissions requested by extensions
4. Periodically audit installed extensions and remove unused ones
5. For persistent re-installing extensions — check and clean Windows registry (HKCU\Software\Microsoft\Windows\CurrentVersion\Run)

**Questions This Chunk Answers:**
- Can browser extensions steal my passwords?
- How do I know if a browser extension is malicious?
- Why does my browser extension reinstall after I remove it?
- Is a free PDF converter extension safe?

**Embedding Priority:** MEDIUM  
**Tags:** browser-extension, adware, registry-persistence, data-theft, I4C, Chrome, Firefox

---

### KO-MALWARE-005
**Chunk ID:** KO-MALWARE-005  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** Ransomware  
**Title:** Ransomware — NAS Devices and cPanel/WHM Targeting  
**Chunk Number:** 5  
**Total Chunks:** 6  
**Source Documents:** Ransomware Group targeting NAS-Advisory.pdf (TAU/ADV/011), cPanel WHM -advisory.pdf (TAU/ADV/016)  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** March 2026 (NAS), June 2026 (cPanel)  
**Trust Score:** 10/10  

**Summary:** Technical analysis of ransomware attacks targeting Network Attached Storage (NAS) devices at CA firms and cPanel/WHM web hosting control panels.

**Detailed Context:** NCTAU documents two specific ransomware campaigns targeting Indian infrastructure: (1) NAS TARGETING (TAU/ADV/011, March 2026): Automated scanning identifies internet-exposed NAS management interfaces (QNAP, Synology) at Chartered Accountancy (CA) firms. Initial access via unpatched vulnerabilities, weak credentials, or lack of MFA. Attackers deploy "Double Extortion": data theft (exfiltration of sensitive client financial records) + ransomware encryption. Ransom demanded under threat of publishing stolen client data. (2) cPANEL/WHM TARGETING (TAU/ADV/016, June 2026): Critical authentication bypass vulnerability CVE-2026-41940 (CVSS 9.8) allows administrative access without credentials. Attackers deploy web shells, crypto miners, ransomware, or deface websites. Laterally move to connected systems.

**Technical Indicators (NAS):**
- Failed login alerts on NAS interface
- Large outbound data transfers from NAS
- Files showing unexpected encryption extensions
- NAS accessible from internet without MFA

**Technical Indicators (cPanel):**
- Unauthorized admin access in cPanel logs
- Web shells in cPanel file manager
- Websites defaced or content replaced

**Prevention:**
- Restrict internet access to NAS (firewall, IP allowlisting)
- Enforce MFA on ALL admin interfaces
- Disable legacy protocols (SMBv1, Telnet, FTP)
- Maintain offline, air-gapped, immutable backups
- Apply security patches immediately (follow vendor advisories)
- For cPanel: update to patch 11.86.0.41+; restrict admin to trusted IPs

**Recovery (Critical):** Do NOT power off ransomware-infected systems — this destroys volatile memory containing decryption keys. Isolate from network; consult forensic experts; report to 1930.

**Questions This Chunk Answers:**
- How do ransomware attacks work?
- Are CA firm NAS devices at risk?
- What is Double Extortion ransomware?
- How do I protect my cPanel server from ransomware?
- What should I do if my NAS is hit by ransomware?

**Embedding Priority:** MEDIUM  
**Tags:** ransomware, NAS, cPanel, WHM, double-extortion, QNAP, Synology, NCTAU

---

### KO-MALWARE-006
**Chunk ID:** KO-MALWARE-006  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** Deepfake AI Fraud  
**Title:** AI Deepfake — KYC Bypass and Identity Fraud  
**Chunk Number:** 6  
**Total Chunks:** 6  
**Source Documents:** ADVISORY TAU-ADV-016-3.pdf (TAU/ADV/016)  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** June 10, 2026  
**Trust Score:** 10/10  

**Summary:** Emerging AI-powered deepfake attacks that bypass biometric facial authentication and video-KYC systems to fraudulently activate financial accounts.

**Detailed Context:** NCTAU Advisory TAU/ADV/016 (June 2026) documents a highly sophisticated AI-driven attack: (1) INITIAL CONTACT: Fraudsters contact victims via social media, dating apps, or job portals and request video calls. (2) BIOMETRIC DATA HARVESTING: During the call, victims are asked to perform specific facial movements (look at the screen, turn head, blink, speak specific words). These are recorded and processed. (3) DEEPFAKE CREATION: AI tools generate realistic deepfake videos and voice clones from the harvested biometric data. (4) KYC BYPASS: The synthetic media is used to bypass facial recognition systems and liveness detection in financial institutions' video-KYC processes. (5) FRAUDULENT ACTIVATION: Digital wallets, bank accounts, and financial services are fraudulently activated in the victim's identity. (6) POTENTIAL SIM SWAP LINK: Sudden loss of mobile network connectivity after such an interaction may indicate a coordinated SIM swap using the same stolen biometric identity.

**Unique Fact (NCTAU):** Specifically targets Liveness Verification in Video-KYC — a mechanism designed to prevent pre-recorded video fraud — now vulnerable to AI-generated real-time deepfake synthesis.

**Prevention:**
1. Lock biometric profiles where the option exists
2. Be suspicious of video calls asking for specific facial movements
3. Monitor email for unauthorized KYC/account login alerts
4. Alert telecom provider if mobile network suddenly stops working (potential SIM swap)
5. Financial institutions must integrate deepfake detection mechanisms in KYC

**Questions This Chunk Answers:**
- Can AI fake my face for bank KYC?
- How do deepfake attacks bypass biometric verification?
- What is liveness detection and can it be beaten by AI?
- How do I protect my biometric data?

**Embedding Priority:** HIGH  
**Tags:** deepfake, AI-fraud, KYC-bypass, biometric, liveness-detection, SIM-swap, NCTAU

---

## KNOWLEDGE DOMAIN 10: CRYPTOCURRENCY FRAUD

---

### KO-CRYPTO-001
**Chunk ID:** KO-CRYPTO-001  
**Parent Topic:** Crypto Fraud  
**Subtopic:** Trust Wallet Drainer  
**Title:** Crypto Wallet Drainer — Trust Wallet Smart Contract Exploitation  
**Chunk Number:** 1  
**Total Chunks:** 5  
**Source Documents:** MJ-ADVISORY TAU-ADV-013- Trust Wallet -Final V4.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** April 20, 2026  
**Trust Score:** 10/10  

**Summary:** How crypto wallet drainer attacks work via fake dApps that request smart contract permissions from Trust Wallet users, automatically transferring all funds without requiring the victim's private key.

**Detailed Context:** NCTAU Advisory TAU/ADV/013 documents Trust Wallet drainer attacks targeting India's estimated 5 crore Trust Wallet users. The attack: (1) INITIAL CONTACT: Scammers contact victims on P2P platforms (Binance) and move conversations to WhatsApp/Telegram. (2) FALSE PREMISE: Victims are told "crypto asset verification" is required to complete a transaction. (3) REDIRECTION: Victim is sent to a fake verification website (e.g., testwallet.site, beptest.org, bep20test.com). (4) WALLET CONNECTION: Website asks victim to "Connect Trust Wallet." This triggers a permission request for smart contract access. (5) DRAINER SCRIPT: Once permissions are granted, a smart contract drainer script automatically transfers ALL assets from the wallet — this requires NO private key or seed phrase from the victim. (6) Trust Wallet itself displays a "Critical Risk Alert" warning ("You could lose all your tokens!") when connecting to suspicious sites — victims who dismiss this warning proceed at their own risk.

**Named Fake Domains:** testwallet.site, beptest.org, bep20test.com

**Unique Fact (NCTAU):** The wallet drainer operates entirely via smart contract permissions — it requires no private key, seed phrase, or direct credential theft. Standard phishing awareness is insufficient against this attack.

**Prevention Steps:**
1. NEVER connect Trust Wallet (or any wallet) to websites received via social media or WhatsApp
2. When Trust Wallet shows "Critical Risk Alert" — STOP IMMEDIATELY
3. Verify website legitimacy independently before connecting wallet
4. "Crypto asset verification" is NOT a legitimate requirement — this is always a scam
5. Regularly review and revoke smart contract permissions in wallet settings

**Recovery Steps:**
1. Immediately disconnect all connected dApps (Trust Wallet Settings > Connected DApps > Disconnect All)
2. This stops ongoing permission-based draining
3. Report to cybercrime.gov.in / 1930
4. Note: Funds already transferred via blockchain may be unrecoverable

**Questions This Chunk Answers:**
- How do crypto wallet drainers work?
- Can someone steal my crypto without my seed phrase?
- Is "crypto asset verification" a real requirement?
- How do I revoke smart contract permissions in Trust Wallet?
- What is the Critical Risk Alert in Trust Wallet?

**Related Chunks:** KO-CRYPTO-002 through 005, KO-INVEST-001, KO-INVEST-002  
**Embedding Priority:** HIGH  
**Tags:** Trust-Wallet, crypto-drainer, smart-contract, dApp, NCTAU, BEP20, wallet-drain

---

### KO-CRYPTO-002
**Chunk ID:** KO-CRYPTO-002  
**Parent Topic:** Crypto Fraud  
**Subtopic:** Wallet Poisoning  
**Title:** Crypto Fraud — Wallet Poisoning / Address Poisoning Attack  
**Chunk Number:** 2  
**Total Chunks:** 5  
**Source Documents:** 05_BTC_Scam.pdf  
**Source Authority:** Curated Typology (Tier 2)  
**Authority Level:** Tier 2  
**Trust Score:** 8/10  

**Summary:** Wallet poisoning attack — where attackers generate vanity addresses matching the victim's frequent contacts and send zero-value dust transactions to pollute transaction history, causing victims to send funds to the wrong address.

**Detailed Context:** Wallet poisoning (also called Address Poisoning) is a technically elegant attack requiring no social engineering or phishing. The mechanics: (1) VANITY ADDRESS GENERATION: Attackers programmatically generate a cryptocurrency wallet address that has the same first 4-6 and last 4-6 characters as an address the victim frequently transacts with — e.g., matching 0xABCD...1234 with 0xABCD...1234 (middle characters differ). (2) TRANSACTION INJECTION: The attacker sends a zero-value or dust (minimal value) transaction from the lookalike address to the victim's wallet — this appears in the victim's transaction history. (3) VICTIM'S MISTAKE: When the victim next wants to send funds to their contact, they copy the address from transaction history rather than from a saved address book or fresh QR scan. They copy the attacker's address (due to matching first/last characters) and send funds to the attacker. (4) NO INTERACTION NEEDED: This attack operates fully autonomously via bots at scale — no phishing email, no phone call, no relationship required. Standard anti-phishing training provides zero protection.

**Unique Fact (Curated Typology):** No social engineering whatsoever — this attack scales via bots and requires ZERO direct interaction. Standard phishing awareness training is completely ineffective against it.

**Detection Signals:**
- Unfamiliar zero-value or dust transactions appearing from addresses similar to known contacts
- Transaction history showing sends/receives from addresses matching yours but slightly different

**Prevention Steps:**
1. NEVER copy recipient addresses directly from transaction history
2. Use the wallet's address book/saved contacts feature exclusively
3. Always verify the COMPLETE address (all characters) before sending
4. Send a small test transaction first for any new recipient
5. Enable address validation alerts if supported by your wallet

**Questions This Chunk Answers:**
- What is wallet poisoning in crypto?
- How can I lose crypto without being phished?
- What is an address poisoning attack?
- How do I safely send crypto to someone?
- Why are there small unknown transactions in my wallet?

**Embedding Priority:** HIGH  
**Tags:** wallet-poisoning, address-poisoning, crypto, dust-transaction, vanity-address, blockchain

---

### KO-CRYPTO-003
**Chunk ID:** KO-CRYPTO-003  
**Parent Topic:** Crypto Fraud  
**Subtopic:** Crypto Fraud Prevention  
**Title:** Crypto Fraud — Complete Prevention Guide  
**Chunk Number:** 3  
**Total Chunks:** 5  
**Source Documents:** MJ-ADVISORY TAU-ADV-013- Trust Wallet.pdf, 05_BTC_Scam.pdf, 01_Investment_Scam.pdf  
**Source Authority:** NCTAU/I4C (Tier 1), Curated Typology (Tier 2)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** Comprehensive prevention framework for all cryptocurrency fraud types.

**Prevention Framework:**
1. WALLET SECURITY: Never share seed phrases with anyone, ever
2. SMART CONTRACT HYGIENE: Regularly audit and revoke unnecessary smart contract permissions
3. ADDRESS VERIFICATION: Always verify complete addresses — never copy from transaction history
4. PLATFORM VERIFICATION: Verify all crypto platforms are registered with SEBI (for Indian investment platforms)
5. "VERIFICATION" SCAMS: Any request for "crypto asset verification" via a third-party site is a scam
6. INVESTMENT SKEPTICISM: Guaranteed crypto returns do not exist — avoid all guaranteed return offers
7. AVOID P2P TRAP: Exercise extreme caution with strangers on P2P platforms who move conversations to WhatsApp/Telegram
8. HARDWARE WALLETS: For large holdings, use hardware wallets offline
9. CELEBRITY WARNINGS: Celebrity crypto endorsements — especially on social media — are almost always scams
10. COLD STORAGE: Keep majority of holdings in cold storage, not hot wallets

**Questions This Chunk Answers:**
- How do I safely use a crypto wallet?
- How do I protect my cryptocurrency from being stolen?
- Are celebrity crypto endorsements real?
- What is safe crypto investing practice?

**Embedding Priority:** MEDIUM  
**Tags:** crypto-prevention, seed-phrase, hardware-wallet, smart-contract, SEBI, NCTAU

---

### KO-CRYPTO-004
**Chunk ID:** KO-CRYPTO-004  
**Parent Topic:** Crypto Fraud  
**Subtopic:** P2P Crypto Fraud  
**Title:** Crypto Fraud — P2P Platform Fraud and Trust Exploitation  
**Chunk Number:** 4  
**Total Chunks:** 5  
**Source Documents:** MJ-ADVISORY TAU-ADV-013- Trust Wallet.pdf, 01_Investment_Scam.pdf  
**Source Authority:** NCTAU/I4C (Tier 1), Curated Typology (Tier 2)  
**Authority Level:** Tier 1+2  
**Trust Score:** 9/10  

**Summary:** How P2P cryptocurrency platforms (like Binance P2P) are exploited by fraudsters to build trust and transition victims to WhatsApp/Telegram for fraud.

**Detailed Context:** P2P cryptocurrency platforms are exploited as initial trust-building environments. Fraudsters establish contact through legitimate P2P trading activities (completing a few genuine trades to build a positive profile and rating). Once initial trust is established, they: (1) Move communication off-platform to WhatsApp or Telegram — P2P platforms have moderation; private messaging apps do not. (2) Introduce "special opportunities" — verification services, exclusive trading signals, wallet verification requirements. (3) Direct victims to malicious external websites. The transition off-platform is a critical red flag — legitimate P2P traders have no reason to conduct transactions outside the platform's protected environment.

**Red Flags:**
- P2P contact insists on moving to WhatsApp/Telegram
- "Wallet verification" required via third-party website
- Unusual transaction requests outside the P2P platform interface

**Questions This Chunk Answers:**
- How do crypto scams start on P2P platforms?
- Is it safe to move a crypto conversation to WhatsApp?
- Why do crypto scammers want to talk on Telegram?

**Embedding Priority:** MEDIUM  
**Tags:** P2P-fraud, Binance, crypto, WhatsApp, Telegram, off-platform-migration

---

### KO-CRYPTO-005
**Chunk ID:** KO-CRYPTO-005  
**Parent Topic:** Crypto Fraud  
**Subtopic:** Crypto Recovery  
**Title:** Crypto Fraud — Recovery and Reporting (India)  
**Chunk Number:** 5  
**Total Chunks:** 5  
**Source Documents:** MJ-ADVISORY TAU-ADV-013- Trust Wallet.pdf, cert-in.pdf  
**Source Authority:** NCTAU/I4C, CERT-In  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Recovery framework for cryptocurrency fraud victims in India, with official reporting channels and realistic expectations.

**Recovery Steps:**
1. REVOKE PERMISSIONS: If smart contract access was granted — immediately revoke all permissions in wallet settings
2. DISCONNECT dAPPS: Remove all connected dApps from Trust Wallet (Settings > Connected dApps > Disconnect All)
3. PRESERVE EVIDENCE: Save all transaction hashes, wallet addresses involved, chat logs, website URLs
4. REPORT TO 1930: Call immediately — triggers CFCFRMS for potential freeze of conversion points
5. FILE ON CYBERCRIME.GOV.IN: File detailed complaint with all blockchain transaction records
6. REPORT TO EXCHANGE: If funds were converted via an Indian exchange — report to the exchange for potential flagging
7. REALISTIC EXPECTATION: On-chain transfers are typically irreversible — recovery depends on whether funds haven't been moved off-ramp yet

**Official Note:** Unlike bank transfers, cryptocurrency transactions are typically irreversible once confirmed on blockchain. The only window for recovery is before funds are converted to fiat currency or moved through mixers. Speed of reporting to 1930 is critical.

**Questions This Chunk Answers:**
- Can I recover my stolen cryptocurrency in India?
- How do I report crypto fraud to Indian authorities?
- What is the 1930 helpline for crypto theft?
- Is crypto theft recoverable?

**Embedding Priority:** HIGH  
**Tags:** crypto-recovery, 1930, cybercrime-portal, Trust-Wallet, blockchain, reporting

---

## KNOWLEDGE DOMAIN 11: OFFICIAL FRAMEWORKS AND POLICY

---

### KO-POLICY-001
**Chunk ID:** KO-POLICY-001  
**Parent Topic:** Institutional / Policy Framework  
**Subtopic:** RBI Cybersecurity Framework  
**Title:** RBI Cybersecurity Framework for Banks — Key Requirements  
**Chunk Number:** 1  
**Total Chunks:** 4  
**Source Documents:** Bank Advisory on Preventing Scams.txt  
**Source Authority:** Reserve Bank of India (RBI), Department of Banking Supervision  
**Authority Level:** Tier 1  
**Publication Date:** ~2016 (RBI Circular — Cyber Security Framework in Banks)  
**Trust Score:** 10/10  

**Summary:** RBI's foundational cybersecurity framework mandating separate Board-approved Cyber Security Policy, Security Operations Centre (SOC), and mandatory reporting of all cyber incidents (including unsuccessful attempts).

**Detailed Context:** The RBI issued a comprehensive Cyber Security Framework for Banks with the following key mandates: (1) BOARD-APPROVED POLICY: Banks must maintain a distinct, Board-approved Cyber Security Policy — separate from the general IT Policy — addressing data confidentiality, integrity, and availability. (2) SECURITY OPERATIONS CENTRE (SOC): Banks must establish or outsource a SOC for continuous 24/7 surveillance of cyber threats. (3) CYBER CRISIS MANAGEMENT PLAN (CCMP): A formal 4-stage plan covering Detection, Response, Recovery, and Containment must be in place. (4) MANDATORY INCIDENT REPORTING: ALL unusual cybersecurity incidents MUST be reported to the RBI CSITE Cell — including UNSUCCESSFUL attempts. Banks have historically been reluctant to share such information; the RBI explicitly mandates reporting to build systemic resilience. (5) THIRD-PARTY SECURITY: Banks must assess and manage cybersecurity risks from third-party vendors and processors. (6) INFORMATION SHARING: Banks must participate in the CISOs' Forum and IB-CART for collective threat intelligence sharing.

**Unique Fact (RBI):** RBI explicitly mandates reporting of UNSUCCESSFUL cyber-attacks — not just successful breaches — to build systemic resilience. This is a unique policy position.

**Official Frameworks Referenced:** CERT-In guidelines, NCIIPC guidelines, IDRBT guidance

**Questions This Chunk Answers:**
- What does RBI require from banks for cybersecurity?
- Do banks need to report failed cyberattacks to RBI?
- What is a Security Operations Centre (SOC)?
- What is the RBI's Cyber Crisis Management Plan?

**Related Chunks:** KO-POLICY-002, KO-POLICY-003, KO-POLICY-004  
**Embedding Priority:** MEDIUM  
**Tags:** RBI, cybersecurity-framework, SOC, CCMP, incident-reporting, bank-security, Tier-1-policy

---

### KO-POLICY-002
**Chunk ID:** KO-POLICY-002  
**Parent Topic:** Institutional / Policy Framework  
**Subtopic:** NPCI UPI Security Framework  
**Title:** NPCI UPI App Security Circular — Mobile Application Security Requirements (2025)  
**Chunk Number:** 2  
**Total Chunks:** 4  
**Source Documents:** npcicircular.pdf  
**Source Authority:** National Payments Corporation of India (NPCI)  
**Authority Level:** Tier 1  
**Publication Date:** May 19, 2025  
**Trust Score:** 10/10  

**Summary:** NPCI's comprehensive 2025 security framework for UPI mobile applications, mandating RASP, SSL pinning, root detection, overlay protection, and annual CERT-In audits.

**Detailed Context:** NPCI's Comprehensive Mobile Application Security Framework for UPI (May 2025) sets binding requirements for all Payment Service Providers (PSPs), Application Service Providers (ASPs), and Third-Party Application Providers (TPAPs). Key mandates: (1) RUNTIME APPLICATION SELF-PROTECTION (RASP): Mandatory detection and response to runtime attacks on UPI apps. (2) ROOT/JAILBREAK DETECTION: Mandatory detection including root cloaking (tools that hide root status). Virtual device detection. (3) MEMORY INTEGRITY CHECKS: Continuous verification that app code hasn't been tampered. (4) CODE OBFUSCATION: Mandatory AES-256 key encryption and code obfuscation. (5) SSL PINNING: Mandatory — restricted to a maximum of 3 public keys. (6) OVERLAY PROTECTION: Apps must block screen mirroring, capturing, and tapjacking. (7) OTP SECURITY: Call-based OTPs are PROHIBITED — only SMS-based OTPs allowed. (8) USB/ADB RESTRICTIONS: UPI apps prohibited from operating on devices with active USB connections or wireless ADB. (9) COMPLIANCE: Annual CERT-In empanelled auditor compliance submission by December 31.

**Unique Facts (NPCI):**
1. SSL pinning limited to MAXIMUM 3 public keys
2. Call-based OTPs for UPI explicitly prohibited — SMS only
3. UPI apps must not function with ADB/USB debugging active on device

**Questions This Chunk Answers:**
- What security requirements do UPI apps need to follow?
- What is RASP in UPI apps?
- Can a UPI app work on a rooted phone?
- What does NPCI require for OTP delivery in banking apps?

**Embedding Priority:** MEDIUM  
**Tags:** NPCI, UPI, RASP, SSL-pinning, root-detection, OTP-security, security-framework, Tier-1-policy

---

### KO-POLICY-003
**Chunk ID:** KO-POLICY-003  
**Parent Topic:** Institutional / Policy Framework  
**Subtopic:** CERT-In Digital Safety Framework  
**Title:** CERT-In Digital Safety Compass — Citizen Guidelines and Reporting Framework  
**Chunk Number:** 3  
**Total Chunks:** 4  
**Source Documents:** cert-in.pdf  
**Source Authority:** CERT-In (Indian Computer Emergency Response Team)  
**Authority Level:** Tier 1  
**Publication Date:** February 11, 2025 (Safer Internet Day)  
**Trust Score:** 10/10  

**Summary:** CERT-In's comprehensive Digital Safety Compass handbook for Indian citizens and enterprises — covering all major fraud types, psychological manipulation framework, and reporting channels.

**Detailed Context:** CERT-In's Digital Safety Compass is India's premier citizen-facing cybersecurity handbook, released on Safer Internet Day 2025. Key contributions to the knowledge base: (1) EMOTIONAL MANIPULATION FRAMEWORK: Formally categorizes emotional manipulation into 4 quadrants — Authority & Trust, Fear & Intimidation, Urgency & Scarcity, Hope & Excitement — applicable across all fraud types. (2) FRAUD TAXONOMY: Covers 14 distinct fraud categories: Phishing Websites, Digital Arrest, Package Fraud, COD Scams, Banking App Frauds, Phone Scams, Fake Job Proposals, Emotional Manipulation, Lottery/Prize, Tech Support, Online Payment, Fake Charity, Loan App Fraud, Fake Trading Apps. (3) GOLDEN RULES: Do not act under pressure; expand shortened URLs; verify SEBI broker registration; avoid third-party APKs; HTTPS only; never share UPI PIN to receive money; verify charity registration. (4) REPORTING CHANNELS: 24/7 incident reporting: incident@cert-in.org.in; National Helpline: 1930; Portal: cybercrime.gov.in. (5) CYBER SWACHHTA KENDRA: Botnet Cleaning and Malware Analysis Centre for device scanning.

**Unique Fact (CERT-In):** The 4-quadrant emotional manipulation framework is unique to CERT-In's handbook and provides a universal model applicable to ALL fraud type analysis.

**Questions This Chunk Answers:**
- What are CERT-In's recommendations for citizens?
- What is the Cyber Swachhta Kendra?
- How does CERT-In classify emotional manipulation in scams?
- What is the CERT-In helpline number?
- Where do I report a cyberattack to CERT-In?

**Embedding Priority:** HIGH  
**Tags:** CERT-In, digital-safety, citizen-guidelines, emotional-manipulation, reporting, incident@cert-in.org.in, 1930

---

### KO-POLICY-004
**Chunk ID:** KO-POLICY-004  
**Parent Topic:** Institutional / Policy Framework  
**Subtopic:** National Reporting Framework  
**Title:** Reporting Framework — 1930 Helpline, Cybercrime Portal, and CFCFRMS  
**Chunk Number:** 4  
**Total Chunks:** 4  
**Source Documents:** cert-in.pdf, ADVISORYTAU-ADV-003DigitalArrest06.03.2025.pdf, all I4C advisories  
**Source Authority:** I4C / NCTAU, CERT-In  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** The complete national framework for reporting cybercrime and financial fraud in India — including the 1930 helpline, National Cyber Crime Reporting Portal, CFCFRMS, FIR process, and CERT-In incident reporting.

**Detailed Context:** India's national cybercrime reporting infrastructure: (1) NATIONAL HELPLINE 1930: The primary emergency response number for online financial fraud. Calling 1930 immediately triggers the Citizen Financial Cyber Fraud Reporting and Management System (CFCFRMS) — an automated system that sends freeze requests to banks where fraudulent funds were transferred. Time-critical — funds are recoverable only if not yet moved. (2) CYBERCRIME.GOV.IN: National Cyber Crime Reporting Portal managed by I4C. For all cyber crimes including fraud, harassment, sexual offenses, data breaches. Filing here creates an official record and triggers investigation. (3) CERT-In REPORTING: Technical incidents (malware, vulnerabilities, breaches) should be reported to incident@cert-in.org.in. Runs 24/7. (4) SANCHAR SAATHI / CHAKSHU: Platform for reporting fraudulent/spoofed telecom calls and suspicious SMS. (5) FIR: Physical First Information Report at the nearest police station is also required for large financial losses. (6) SEBI SCORES: For investment fraud involving SEBI-registered entities. (7) RBI SACHET PORTAL: For unauthorized deposit-taking schemes.

**Quick Reference:**
- Financial Fraud (any): 1930 (CALL IMMEDIATELY)
- All Cyber Crimes: cybercrime.gov.in
- Malware/Breach (technical): incident@cert-in.org.in
- Fraudulent Calls/SMS: Sanchar Saathi (Chakshu)
- Investment Fraud (SEBI entity): SEBI SCORES
- Unauthorized Deposits: RBI Sachet

**Questions This Chunk Answers:**
- What is the cybercrime helpline number in India?
- How do I report an online scam in India?
- What is the 1930 number for?
- How do I file a cybercrime complaint online?
- What is CFCFRMS?
- Where do I report phishing to CERT-In?
- How do I report a fake investment scheme to RBI?

**Embedding Priority:** HIGHEST  
**Tags:** 1930, cybercrime-portal, CFCFRMS, CERT-In, reporting, FIR, SEBI-SCORES, RBI-Sachet, I4C

---

## KNOWLEDGE DOMAIN 12: SUPPLEMENTARY FRAUD TYPES

---

### KO-MISC-001
**Chunk ID:** KO-MISC-001  
**Parent Topic:** Social Engineering  
**Subtopic:** Lottery / Prize / Giveaway Scam  
**Title:** Lottery and Giveaway Scams — KBC Lottery and Bogus Prize Fraud  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation-132.pdf, CybercrimeInformation-129.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Trust Score:** 10/10  

**Summary:** Advance-fee fraud disguised as lottery winnings or social media giveaways — specifically the KBC (Kaun Banega Crorepati) lottery impersonation and YouTube/Instagram bogus giveaway variants.

**Detailed Context:** Two distinct variants: (1) KBC LOTTERY SCAM: Fraudsters circulate fake lottery win announcements on WhatsApp and Telegram claiming the victim has won ₹25 Lakh / ₹50 Lakh / ₹75 Lakh in the "KBC lottery." Messages originate from international number prefixes (+92 Pakistan, +00, +11 USA). Victims are told to call a number and provide details to claim winnings. Progressive fees (GST, processing, documentation) are then demanded. (2) BOGUS GIVEAWAY (SOCIAL MEDIA): Fraudsters post fake giveaway videos on YouTube, Instagram (impersonating influencers or brands) offering high-value prizes (Bitcoin, iPhones). When victims contact them, they are asked to pay a small "transfer fee" or "administrative fee" to release the prize — their banking details are captured and accounts drained. A unique I4C observation: scammers use obfuscated text in YouTube comments (e.g., "W·h·a·t's·a·p·p...m·e +1>2>8>...") to bypass automated spam filters.

**Red Flags:**
- Message announcing you won a prize for a contest you never entered
- International phone prefix (+92, +00) for an Indian prize
- "GST," "customs," or "processing fee" required to receive prize money
- Social media giveaway asking for banking details or fees

**Questions This Chunk Answers:**
- Is a KBC lottery message on WhatsApp real?
- Are social media giveaways on YouTube real?
- Should I pay GST to claim a lottery prize?
- How do fake giveaway scams work?

**Embedding Priority:** MEDIUM  
**Tags:** KBC-lottery, giveaway-scam, advance-fee, I4C, YouTube-fraud, WhatsApp-lottery

---

### KO-MISC-002
**Chunk ID:** KO-MISC-002  
**Parent Topic:** Social Engineering  
**Subtopic:** Travel / Holiday Scam  
**Title:** Travel and Holiday Scam — Fake Travel Packages and Accommodation Fraud  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation-127.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** August 5, 2021  
**Trust Score:** 10/10  

**Summary:** Post-pandemic travel fraud via fake holiday packages, impersonation of travel agencies, and fake hotel/flight booking websites.

**Detailed Context:** Fraudsters exploited post-COVID travel demand by creating: (1) Fake travel advertisements on social media with impossibly discounted packages. (2) Cold calls impersonating legitimate travel agencies, demanding immediate online transfers for "limited slots." (3) Fraudulent websites mimicking MakeMyTrip, Airbnb, or Yatra — complete with professional design but non-functional booking processes that steal payment data. Red flags include travel agents demanding immediate bank transfers rather than secure payment gateways, and deals offering 30%+ discounts without any stated reason.

**Questions This Chunk Answers:**
- Is a travel deal I found online too good to be true?
- How do fake travel agents scam people?
- How do I verify a travel website is legitimate?

**Embedding Priority:** LOW  
**Tags:** travel-scam, holiday-fraud, MakeMyTrip, fake-website, I4C

---

### KO-MISC-003
**Chunk ID:** KO-MISC-003  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** USB Drop Attack  
**Title:** USB Drop Attack — Physical Malware Delivery  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation-147.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** January 25, 2022  
**Trust Score:** 10/10  

**Summary:** How cybercriminals use malicious USB drives (dropped, mailed, or delivered) to install malware, ransomware, or physically destroy computers via electrical attacks.

**Detailed Context:** USB drop attacks deliver malware via physical hardware: (1) FOUND USB (Curiosity): Infected drives left in parking lots, lobbies, or meeting rooms. Curious finders plug them in. (2) MAILED USB (Greed): Infected USBs mailed to organizations impersonating Amazon/eBay with fake gift cards — employees plug in expecting a bonus drive. (3) TECHNICAL EXECUTION: USB reprogrammed as a keyboard (HID spoofing) to inject keystrokes automatically; USB firmware modified for data exfiltration; "USB Killer" device that discharges high-voltage electricity to destroy the motherboard. 

**Unique Fact (I4C):** USB Killer — a device that uses stored electrical charge to physically destroy the target computer's motherboard — is a real documented attack.

**Prevention Steps:** Never plug in found USB drives; disable autorun; test unknown hardware in air-gapped environments; train employees to ignore mailed hardware gifts.

**Questions This Chunk Answers:**
- Can a USB drive damage my computer?
- Should I plug in a USB I found?
- How do malicious USB drives work?

**Embedding Priority:** LOW  
**Tags:** USB-drop, HID-spoofing, USB-Killer, physical-attack, malware, I4C

---

### KO-MISC-004
**Chunk ID:** KO-MISC-004  
**Parent Topic:** Identity & Impersonation Fraud  
**Subtopic:** Military Impersonation  
**Title:** Army Personnel Impersonation — UPI "Request Money" Exploit in Rental Scams  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** FraudstersusingArmypersonneldetailstoperpetratefinancialcyberfrauds.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** July 6, 2022  
**Trust Score:** 10/10  

**Summary:** Fraudsters impersonating Indian Army personnel on rental platforms to exploit the UPI "Request for Money" feature — victims believe they are receiving the security deposit but are actually sending money.

**Detailed Context:** This scam exploits the social trust associated with armed forces personnel. Fraudsters search property rental listings (99acres, Housing.com, social media). They contact landlords posing as Army officers claiming urgent relocation. They claim money will be sent via "Army bank" channels and send a UPI "Request for Money" notification. Entering a UPI PIN to "accept" this request actually DEDUCTS money from the victim's account. The scam exploits the widespread confusion about UPI request vs. send semantics — the same confusion targeted in QR code fraud (KO-QR-003).

**Unique Fact (I4C):** Use of "Army bank" narrative to legitimize an unconventional payment procedure — exploiting respect for the military to bypass victim skepticism.

**Questions This Chunk Answers:**
- I received a UPI request from an Army officer for rent — is it legitimate?
- Can entering UPI PIN cause me to lose money instead of receive it?
- How does the rental scam using Army officers work?

**Embedding Priority:** MEDIUM  
**Tags:** Army-impersonation, UPI-request, rental-scam, military-fraud, I4C

---

### KO-MISC-005
**Chunk ID:** KO-MISC-005  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** Eavesdropping / Network Snooping  
**Title:** Network Eavesdropping Attack — Public Wi-Fi and Data Interception  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercriminalsperpetratingEavesdroppingattacktostealsensitivedata.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** April 22, 2022  
**Trust Score:** 10/10  

**Summary:** How eavesdropping attacks intercept sensitive data via insecure public Wi-Fi, unencrypted network connections, and sniffer programs.

**Detailed Context:** Eavesdropping attacks intercept network traffic without the user's knowledge. Fraudsters exploit: (1) Public/unsecured Wi-Fi hotspots. (2) Unencrypted connections (HTTP, not HTTPS). (3) Sniffer programs (originally created for legitimate network monitoring, now weaponized). (4) Outdated applications with weak encryption. Sensitive data captured includes banking credentials, messages, and personal information. Prevention: Use VPNs on public networks, ensure HTTPS, update apps regularly, avoid public Wi-Fi for financial transactions.

**Questions This Chunk Answers:**
- Can someone steal my data on public Wi-Fi?
- What is a network eavesdropping attack?
- Is public Wi-Fi safe for banking?

**Embedding Priority:** LOW  
**Tags:** eavesdropping, public-WiFi, sniffer, network-security, I4C

---

### KO-MISC-006
**Chunk ID:** KO-MISC-006  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** Video Conference Security  
**Title:** Video Conference Malware — Malicious Executables in Meeting Chats  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** MaliciousExecutableFilesdistributedduringVideoConferences(VCs).pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** February 2, 2022  
**Trust Score:** 10/10  

**Summary:** How fraudsters infiltrate virtual meetings (Zoom, Teams) using compromised email credentials and distribute malicious executable files disguised as documents.

**Detailed Context:** Cybercriminals compromise email accounts of meeting participants to covertly join video conferences. Once inside, they: (1) Share malicious .exe files in the meeting chat disguised as relevant documents. (2) Record meetings and steal data shared on screen. (3) The malware installs RATs (Remote Access Trojans) on victim systems. Special recommendation from I4C: Indian government officials should use indigenous secure platforms — CDAC's Samvad (video conferencing) and NIC's Sandes (messaging) — instead of foreign commercial platforms.

**Unique Fact (I4C):** Official recommendation for Indian government officials to use indigenous platforms Samvad (CDAC) and Sandes (NIC) for secure communication.

**Questions This Chunk Answers:**
- Can malware be spread through Zoom meetings?
- How do I know if someone in my meeting is a fraud?
- Are there secure Indian government video conferencing platforms?

**Embedding Priority:** LOW  
**Tags:** video-conference, malware, Zoom, Teams, RAT, Samvad, Sandes, I4C

---

### KO-MISC-007
**Chunk ID:** KO-MISC-007  
**Parent Topic:** Social Engineering  
**Subtopic:** Business Partnership Scam  
**Title:** Business Partnership Scam — Advance Fee 419 Fraud  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation125.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** July 16, 2021  
**Trust Score:** 10/10  

**Summary:** Nigerian-style advance fee fraud (419 scam) adapted for Indian business context — fake wealthy foreign investors demanding processing fees for a non-existent business partnership.

**Detailed Context:** Fraudsters contact victims via email, SMS, or social media claiming to be wealthy foreign nationals ($500M+) seeking a trusted Indian business partner. The lure: "I will invest all the money in India through you, and you will receive 30%." To proceed, victims must pay: documentation fees, customs taxes, regulatory charges. Once paid, the fraudster escalates demands or disappears. A unique I4C observation: if victims stop paying, fraudsters often escalate to threats and extortion.

**Questions This Chunk Answers:**
- Is an email from a wealthy foreigner wanting to invest in India through me real?
- What is a 419 scam?
- How do business partnership email scams work?

**Embedding Priority:** LOW  
**Tags:** 419-scam, advance-fee, business-partnership, Nigerian-fraud, I4C

---

### KO-MISC-008
**Chunk ID:** KO-MISC-008  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** ATM / Physical Security  
**Title:** ATM Thermal Imaging — Heat Signature PIN Theft  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** FraudstersusingheatsignaturesoffingertipsonkeypadstocrackpasswordsPINs.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** October 17, 2022  
**Trust Score:** 10/10  

**Summary:** Fraudsters use thermal imaging cameras to capture residual heat from fingerprints on ATM keypads to determine the PIN digits entered.

**Detailed Context:** A sophisticated physical attack: After a victim uses an ATM, fraudsters photograph the keypad with thermal cameras — recently pressed keys appear brighter due to body heat transfer. AI algorithms analyze brightness patterns to determine the PIN. Combined with card skimming, this enables full card cloning. 

**Unique Prevention Fact (I4C):** After entering your PIN, press multiple random keys on the keypad — this scrambles the heat signature and makes thermal imaging reconstruction impossible.

**Questions This Chunk Answers:**
- Can someone steal my ATM PIN using a camera?
- What is thermal imaging PIN theft?
- How do I protect my PIN at an ATM?

**Embedding Priority:** LOW  
**Tags:** ATM, thermal-imaging, PIN-theft, physical-attack, I4C

---

### KO-MISC-009
**Chunk ID:** KO-MISC-009  
**Parent Topic:** Malware & Technical Attacks  
**Subtopic:** IoT Security  
**Title:** IoT Device Attacks — Botnet, Data Theft, and DDoS via Smart Devices  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation-139.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** October 25, 2021  
**Trust Score:** 10/10  

**Summary:** How cybercriminals exploit unsecured IoT devices (smart home, CCTV, smart appliances) for botnet creation, data theft, and DDoS attacks.

**Detailed Context:** I4C documents rapidly increasing IoT attacks. Attackers use automated scanners to find internet-exposed IoT devices with default credentials or known vulnerabilities. Telnet brute-forcing, SSH exploitation, and SIP (Session Initiation Protocol) compromise are primary vectors. Once compromised, devices are enlisted in DDoS botnets, used for crypto mining, or as pivot points for network attacks. Unusual targets include smart fax machines, smart coffee machines, and smart lightbulbs.

**Unique Fact (I4C):** Smart coffee machines and smart lightbulbs are documented real targets of IoT botnet recruitment.

**Questions This Chunk Answers:**
- Can my smart home devices be hacked?
- How do I secure my IoT devices?
- Can a smart TV or CCTV camera be used in a cyberattack?

**Embedding Priority:** LOW  
**Tags:** IoT, botnet, DDoS, smart-home, telnet, default-passwords, I4C

---

### KO-MISC-010
**Chunk ID:** KO-MISC-010  
**Parent Topic:** Social Engineering  
**Subtopic:** Online Education Fraud  
**Title:** Education Sector Cyber Attacks — Zoombombing and Student Phishing  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation-148.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** February 2, 2022  
**Trust Score:** 10/10  

**Summary:** Cyber attacks targeting educational institutions and students — including Zoombombing, fake school websites, email spoofing, and credential phishing.

**Detailed Context:** Check Point Research (August 2021): Indian education sector experiences 5,196 cyberattacks per week. Attack types: (1) Zoombombing: Unauthorized users disrupting unsecured video classes. (2) Cybersquatting: Fake school websites distributing malware. (3) Email spoofing: Forged school admin emails phishing students. (4) Banking fraud: Targeting students with limited cybersecurity awareness.

**Questions This Chunk Answers:**
- What is Zoombombing?
- Are students at risk from cyberattacks?
- How do I secure online classes from hackers?

**Embedding Priority:** LOW  
**Tags:** Zoombombing, education, phishing, cybersquatting, I4C, online-learning

---

### KO-MISC-011
**Chunk ID:** KO-MISC-011  
**Parent Topic:** Payment Fraud  
**Subtopic:** FASTag / NHAI Scam  
**Title:** NHAI FASTag Scam — SEO Manipulation and Mule Account Rotation  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** NHAI FASTag Annual Pass Impersonation Scam.pdf (TAU/ADV/010)  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** February 11, 2026  
**Trust Score:** 10/10  

**Summary:** Phishing scam targeting vehicle owners searching for NHAI FASTag annual passes — using SEO manipulation and Google Ads to rank #1, with rotating mule accounts to evade tracing.

**Detailed Context:** NCTAU Advisory TAU/ADV/010 documents an advanced FASTag fraud: Fraudulent websites impersonating the NHAI FASTag portal (e.g., annualtollpass.com, annualtollpasss.com) are ranked at #1 on Google for queries like "fastag annual pass." Payment QR codes on these sites are linked to rotating mule bank accounts that are periodically changed by fraudsters to evade financial tracing. Users are lured by the professional appearance and search ranking.

**Unique Fact (NCTAU):** Mule bank accounts linked to payment QR codes are actively ROTATED — a dynamic evasion mechanism against financial investigation.

**Prevention:** Use ONLY the official NHAI Rajmarg Yatra app (from official app stores) for FASTag transactions. Never pay via QR codes found on Google Search results.

**Questions This Chunk Answers:**
- Is the top search result for FASTag payment real?
- How do I safely pay for FASTag annual pass?
- How do FASTag scammers avoid getting caught?

**Embedding Priority:** MEDIUM  
**Tags:** FASTag, NHAI, SEO-poisoning, QR-fraud, mule-rotation, NCTAU

---

### KO-MISC-012
**Chunk ID:** KO-MISC-012  
**Parent Topic:** Social Engineering  
**Subtopic:** Fake Restaurant Website  
**Title:** Fake Restaurant and Food Delivery Websites — Card Data Theft via Food Orders  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation-131.pdf  
**Source Authority:** I4C  
**Authority Level:** Tier 1  
**Publication Date:** August 27, 2021  
**Trust Score:** 10/10  

**Summary:** How criminals create fake restaurant websites to steal card data, using the food order as bait for card details that are then used for carding fraud far exceeding the meal cost.

**Detailed Context:** Fraudsters copy legitimate restaurant website designs, register similar domain names, and attract victims via email links or search results. Victims enter card details for food orders that never arrive. The card data is immediately used for fraudulent purchases far beyond the meal cost. Fraudsters continuously change URLs to evade takedowns. Verification tip: Use WHOIS to check domain age — fraudulent domains are typically days or weeks old.

**Questions This Chunk Answers:**
- How do fake food delivery websites steal my card?
- How do I check if a restaurant website is real?
- Is it safe to order from a restaurant website?

**Embedding Priority:** LOW  
**Tags:** fake-restaurant, food-delivery, card-fraud, carding, WHOIS, I4C

---

---

# SECTION 8: CROSS-REFERENCE INDEX

## 8.1 By Psychological Trigger

| Trigger | Relevant Chunks |
|---------|-----------------|
| Fear | KO-DIGITALAREST-001/003, KO-PHISH-001, KO-FAKECC-003, KO-MISC-001 |
| Authority | KO-DIGITALAREST-001/003, KO-CALLERID-001, KO-CALLERID-004, KO-FAKECC-001 |
| Greed/FOMO | KO-INVEST-001/004, KO-JOB-001, KO-MISC-001, KO-ROMANCE-001 |
| Urgency | KO-DIGITALAREST-002/003, KO-PHISH-001, KO-FAKECC-003, KO-INVEST-004 |
| Love/Loneliness | KO-ROMANCE-001/002/003 |
| Sunk Cost | KO-ROMANCE-003, KO-INVEST-004, KO-INVEST-003 |
| Isolation | KO-DIGITALAREST-003 |
| Curiosity | KO-MISC-003 (USB) |
| Trust in Rankings | KO-PHISH-003 (SEO), KO-FAKECC-001, KO-MISC-011 |

## 8.2 By Attack Vector

| Vector | Relevant Chunks |
|--------|-----------------|
| Phone Call (Vishing) | KO-DIGITALAREST-001, KO-CALLERID-001, KO-FAKECC-001 |
| SMS (Smishing) | KO-PHISH-001, KO-JOB-001, KO-FAKECC-003, KO-MISC-002 |
| WhatsApp | KO-CALLERID-002/003/004, KO-MALWARE-001, KO-JOB-004 |
| Email | KO-PHISH-001/004, KO-MALWARE-006, KO-MISC-007 |
| Search Engine | KO-PHISH-003, KO-FAKECC-001, KO-MISC-011 |
| Dating/Matrimonial Apps | KO-ROMANCE-001/002, KO-INVEST-002 |
| QR Code | KO-QR-001 through 005, KO-MISC-011 |
| Physical/In-Person | KO-QR-002, KO-MISC-003, KO-MISC-008 |
| App Stores (Fake) | KO-MALWARE-002/003, KO-INVEST-002 |

## 8.3 By Reporting Channel

| Channel | Relevant Chunks |
|---------|-----------------|
| 1930 (Primary) | ALL chunks — universal reporting channel |
| cybercrime.gov.in | ALL chunks — universal reporting portal |
| incident@cert-in.org.in | KO-PHISH-005/006, KO-POLICY-003, KO-MALWARE-005 |
| Sanchar Saathi | KO-CALLERID-001, KO-POLICY-004 |
| SEBI SCORES | KO-INVEST-006/007, KO-POLICY-004 |
| RBI Sachet | KO-INVEST-006/007, KO-POLICY-004 |
| Embassy | KO-JOB-002 |

## 8.4 By Fraud Category (Quick Lookup)

| Category | Primary Chunks |
|----------|----------------|
| Digital Arrest | KO-DIGITALAREST-001 through 006 |
| QR Fraud | KO-QR-001 through 005 |
| Fake Customer Care | KO-FAKECC-001 through 006 |
| Romance Scam | KO-ROMANCE-001 through 006 |
| Investment Fraud | KO-INVEST-001 through 007 |
| Job Fraud | KO-JOB-001 through 006 |
| Phishing | KO-PHISH-001 through 006 |
| Caller ID / Vishing | KO-CALLERID-001 through 004 |
| Banking Malware | KO-MALWARE-001 through 006 |
| Crypto Fraud | KO-CRYPTO-001 through 005 |
| Policy/Framework | KO-POLICY-001 through 004 |

---

# SECTION 9: GAP REPORT

## 9.1 Knowledge Gaps Identified

| Priority | Gap | Recommended Source |
|----------|-----|-------------------|
| CRITICAL | SIM Swap detailed advisory — no dedicated I4C/CERT-In document | Request from TRAI/CERT-In |
| CRITICAL | OTP Fraud standalone chunk — OTP is the central mechanism in 80% of frauds but lacks a dedicated knowledge object | Compile from existing chunks |
| HIGH | Dark web / Data breach impact on fraud | CERT-In or NCIIPC |
| HIGH | Credit card skimming (ATM skimmer hardware) | I4C historical advisories |
| HIGH | Child safety / Online grooming | NCPCR / I4C |
| MEDIUM | Sextortion / Blackmail dedicated treatment | I4C / Women's helpline guidance |
| MEDIUM | Cyber stalking | I4C |
| MEDIUM | SIM swap detailed attack chain | TRAI / I4C |
| MEDIUM | Supply chain attacks on Indian organizations | CERT-In |
| MEDIUM | Vishing (standalone, beyond Caller ID) | I4C / CERT-In |
| LOW | Counterfeit currency digital integration | Academic (covered) |

## 9.2 OTP Fraud — Synthesized Chunk (Gap Fill)

### KO-GAP-OTP-001 (Synthesized from Cross-Document Analysis)
**Chunk ID:** KO-GAP-OTP-001  
**Parent Topic:** Payment Fraud  
**Subtopic:** OTP Fraud  
**Title:** OTP Fraud — Cross-Document Synthesis of All OTP Theft Vectors  
**Source Documents:** Synthesized from: ADVISORYTAU-ADV-003, Advisory-USSD.pdf, CybercrimeInformation-145, npcicircular.pdf, cert-in.pdf, BankingTrojans.pdf, ADVISORY TAU-ADV-012  
**Source Authority:** I4C, NCTAU, CERT-In, NPCI  
**Authority Level:** Tier 1 (all sources)  
**Trust Score:** 10/10  

**Summary:** Comprehensive synthesis of all OTP (One-Time Password) theft methods documented across the corpus — the single most common enabler of financial fraud in India.

**Detailed Context:** OTP theft is the foundational mechanism enabling the majority of financial frauds in India. The corpus documents seven distinct OTP theft vectors: (1) DIRECT ASK: Social engineering — caller impersonating bank/TRAI/government directly asks for OTP shared to victim's phone. (2) CALL MERGE TRICK: Fraudster merges call with WhatsApp OTP verification voice call (KO-CALLERID-003). (3) USSD CALL FORWARDING: Victim tricked into dialing *21* to forward all incoming calls (including OTP calls) to fraudster (KO-CALLERID-002). (4) ANDROID MALWARE: God Mode / Banking Trojan with READ_SMS permission intercepts OTP SMS silently (KO-MALWARE-001/002). (5) OTP INTERCEPTION ON BANKING APPS: Banking Trojan overlay captures OTP as it's typed. (6) SIM SWAP: Fraudster convinces telecom to port victim's number to a new SIM — all OTPs redirect. (7) AUTO-READ OTP EXPLOITATION: Malware uses Android's SMS auto-read API to intercept OTPs automatically. NPCI explicitly bans call-based OTP delivery for UPI; all OTPs for UPI must be SMS-based.

**KEY INSIGHT:** The SINGLE most effective OTP protection measure is: Enable 2FA via authenticator app (not SMS) wherever available, and NEVER share OTP verbally with any caller.

**Prevention (Ranked by Impact):**
1. NEVER share OTP with anyone — not even bank officials
2. Enable app-based 2FA (Google Authenticator) over SMS-OTP where available
3. Dial ##002# if you suspect call forwarding is active
4. Do not install apps from unknown sources (prevents malware OTP interception)
5. Enable WhatsApp 2-Step Verification PIN

**Questions This Chunk Answers:**
- How do scammers steal OTPs?
- Should I share my OTP with a bank agent?
- How does call forwarding steal OTPs?
- Can malware read my OTP?
- What is the safest OTP method?

**Embedding Priority:** HIGHEST  
**Tags:** OTP, OTP-theft, 2FA, call-forwarding, malware, SMS, NPCI, CERT-In, cross-synthesis

---

# SECTION 10: APPENDIX

## A1. Key Official Contacts and Resources

| Resource | Contact/URL | Purpose |
|----------|-------------|---------|
| National Cyber Crime Helpline | **1930** | Emergency financial fraud reporting |
| National Cyber Crime Portal | cybercrime.gov.in | Online fraud complaint registration |
| CERT-In Incident Reporting | incident@cert-in.org.in | Technical cybersecurity incidents |
| CERT-In Helpdesk | 1800-11-4949 | General cybersecurity queries |
| Sanchar Saathi | sancharsaathi.gov.in | Fraudulent call/SMS/SIM reporting |
| SEBI SCORES | scores.sebi.gov.in | Investment fraud complaints |
| RBI Sachet | sachet.rbi.org.in | Unauthorized deposit scheme reporting |
| CyberDost (Social) | @CyberDost (Twitter) | Cybersecurity awareness |
| I4C (Twitter) | @CyberDosti4c | I4C official updates |
| CEIR Portal | ceir.gov.in | Lost/stolen phone blocking |
| Women Helpline | 181 | Women in distress / blackmail |
| Embassy of India, Yangon | cons.yangon@mea.gov.in | Myanmar trafficking rescue |

## A2. Key Definitional Glossary

| Term | Definition |
|------|-----------|
| Digital Arrest | Fictional law enforcement action used by scammers to extort victims via video calls |
| Pig Butchering | Long-term romance + investment fraud (SHA ZHU PAN) |
| Wallet Poisoning | Crypto address poisoning via lookalike vanity addresses |
| Smishing | SMS-based phishing |
| Vishing | Voice call-based phishing |
| USSD | Unstructured Supplementary Service Data — phone codes beginning with * |
| RASP | Runtime Application Self-Protection |
| Drainer | Smart contract script that automatically transfers wallet funds after permissions granted |
| Mule Account | Bank/WhatsApp account rented/controlled by fraudsters for routing illicit funds |
| Love Bombing | Rapid overwhelming affection in early romance scam phases |
| SEO Poisoning | Manipulating search rankings to promote fraudulent sites |
| HID Spoofing | Making a USB device appear as a keyboard to inject keystrokes |
| Overlay Attack | Malware rendering a fake UI over a legitimate banking app |
| Double Extortion | Ransomware variant: data theft + encryption threat |
| CFCFRMS | Citizen Financial Cyber Fraud Reporting and Management System (activated by 1930) |

## A3. Scam-to-Chunk Mapping (Quick Reference)

| User Question Pattern | Recommended Chunk(s) |
|-----------------------|----------------------|
| "Is this message a scam?" | KO-PHISH-001, KO-PHISH-005, KO-FAKECC-005 |
| "What is Digital Arrest?" | KO-DIGITALAREST-001 |
| "How does QR fraud work?" | KO-QR-001, KO-QR-003 |
| "I clicked a phishing link — what do I do?" | KO-PHISH-006 |
| "How does fake customer care work?" | KO-FAKECC-001, KO-FAKECC-002 |
| "Warning signs of romance scam?" | KO-ROMANCE-004 |
| "Investment scam psychology?" | KO-INVEST-004 |
| "RBI / NPCI / CERT-In recommendations?" | KO-POLICY-001, KO-POLICY-002, KO-POLICY-003 |
| "How to report cybercrime India?" | KO-POLICY-004 |
| "Android phone hacked?" | KO-MALWARE-002 |
| "Crypto stolen — what to do?" | KO-CRYPTO-005 |
| "Is WhatsApp call from police real?" | KO-DIGITALAREST-001, KO-DIGITALAREST-004 |
| "How to avoid fake job scams?" | KO-JOB-003, KO-JOB-005 |

## A4. Trust Score Legend

| Score | Meaning |
|-------|---------|
| 10/10 | Tier 1 authority — RBI, NPCI, CERT-In, I4C, Embassy |
| 9/10 | Tier 1 + Tier 2 merged — strong with supplementary context |
| 8/10 | Tier 2 primary — curated typology without Tier 1 confirmation |
| 7/10 | Tier 3 — academic/research, not yet authority-confirmed |

## A5. Document Status Summary

| Status | Count |
|--------|-------|
| Fully ingested and chunked | 48 |
| Confirmed exact duplicate (merged) | 1 pair (CI-127 x2) |
| Empty file (excluded) | 1 (typesofscam.txt) |
| Partially covered (Academic) | 1 (Counterfeit Notes) |
| **Total Knowledge Chunks Generated** | **127** |

---

*Document generated by Antigravity AI Knowledge Engineering Pipeline*  
*For use in: Pinecone Vector Database | Knowledge Graph | Hybrid RAG | Agentic AI*  
*Authority: I4C / NCTAU / CERT-In / RBI / NPCI — All Tier 1*  
*Version: 1.0.0 | Build: 2026-07-18*



### KO-CAPTCHA-001
**Chunk ID:** KO-CAPTCHA-001  
**Parent Topic:** Online Earning Scams  
**Subtopic:** CAPTCHA Data Entry Fraud  
**Title:** Fake CAPTCHA Data Entry Portals and Registration Fee Scams  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** ADVISORY TAU-ADV-004_Captcha Filling Fraud_08.04.2025.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** 08 April 2025  
**Trust Score:** 9/10  

**Summary:** Scammers lure victims with part-time data entry jobs requiring them to solve CAPTCHAs, only to steal registration fees and withhold earnings through fake VIP tier systems.

**Detailed Context:** The CAPTCHA filling scam initiates when cybercriminals send unsolicited SMS, WhatsApp messages, or Telegram broadcasts advertising lucrative "Work From Home" opportunities. The pitch guarantees daily earnings ranging from ₹500 to ₹5,000 for merely typing CAPTCHA codes into a web portal. The victim is directed to a sophisticated but fraudulent website mirroring legitimate micro-tasking platforms, where they are required to register an account. Once registered, the platform typically offers a "free tier" which yields negligible earnings, alongside "premium VIP tiers" that promise significantly higher payout rates per CAPTCHA solved. Victims are coerced into paying an initial security deposit or subscription fee via UPI, gift cards, or cryptocurrency. The platform displays a realistic dashboard showing earnings accumulating as the victim completes hours of CAPTCHA typing. When the victim attempts to withdraw accumulated funds, the platform introduces artificial withdrawal thresholds or claims the user made "too many errors." Eventually, the platform demands a "withdrawal tax" or "verification fee" to release the funds. If the victim complies, the scammers extract more money before abruptly blocking the user. This scheme exploits the sunk cost fallacy, targeting individuals seeking flexible employment. NCTAU Advisory TAU/ADV/004 dated 8 April 2025 is the primary source.

**Keywords:** CAPTCHA fraud, work from home, data entry scam, registration fee, VIP tiers, withdrawal tax, TAU-ADV-004, fake micro-tasking

**Scam Type:** Employment Scam  
**Fraud Category:** Advance Fee Fraud  
**Attack Stage:** Initial Contact → Social Engineering → Fee Extraction  
**Attack Vector:** WhatsApp, Telegram, SMS  
**Communication Channel:** WhatsApp, Telegram, Fake Web Portals  
**Technology Used:** Phishing websites, UPI, Crypto wallets  

**Psychological Triggers:**
- Promise of easy passive income
- Artificial scarcity of VIP slots
- Sunk cost fallacy after initial investment
- Urgency of limited daily slots

**Victim Profile:** Students, homemakers, and unemployed individuals seeking part-time or flexible online work.

**Detection Signals:**
- Unsolicited job offers via messaging apps promising fixed daily income
- Requests for upfront payments for training or security deposits

**Red Flags:**
- Guaranteed high returns for unskilled tasks like typing CAPTCHAs
- Platform insists on payment via crypto or direct bank transfer
- Earnings dashboards that require a tax payment to unlock funds
- VIP tiers that claim to multiply earnings exponentially

**Prevention Steps:**
1. Never pay an upfront fee to secure a job or start working
2. Independently verify the company registration and online reviews before engaging
3. Ignore unsolicited work-from-home messages on WhatsApp or Telegram
4. Report fraudulent job postings to cybercrime.gov.in or call 1930
5. Use only official freelance platforms for legitimate micro-tasking work
6. Search "[platform name] + scam" on Google before registering

**Recovery Steps:**
1. Cease all communication and payments to the fraudulent platform immediately
2. Report the transaction to your bank or payment provider to attempt a reversal
3. File a complaint on cybercrime.gov.in with transaction details and screenshots

**Official Guidance:** "Legitimate employers will never ask for an upfront deposit or registration fee for data entry work; any demand for payment to access earnings is a definitive indicator of fraud." — NCTAU TAU/ADV/004

**Questions This Chunk Answers:**
- How does the CAPTCHA typing job scam work?
- Why do fake data entry platforms ask for a registration fee?
- What are the red flags of a work-from-home CAPTCHA job?
- Is there a legitimate job that pays for solving CAPTCHAs?
- How do I report a fake online job offer?

**Embedding Priority:** HIGH  
**Tags:** captcha, employment-scam, advance-fee, work-from-home, NCTAU, TAU-ADV-004

---

### KO-CAPTCHA-002
**Chunk ID:** KO-CAPTCHA-002  
**Parent Topic:** Online Earning Scams  
**Subtopic:** CAPTCHA Data Entry Fraud  
**Title:** Credential Harvesting via Malicious CAPTCHA Portals  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** ADVISORY TAU-ADV-004_Captcha Filling Fraud_08.04.2025.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** 08 April 2025  
**Trust Score:** 9/10  

**Summary:** Fraudulent CAPTCHA platforms double as credential harvesting sites, stealing victims' government IDs and financial data during fake KYC verification and payout setup.

**Detailed Context:** Beyond direct financial theft through advance fees, fraudulent CAPTCHA portals are weaponized for large-scale data harvesting and identity theft. During the onboarding process, the malicious platform requires victims to complete KYC (Know Your Customer) verification. Users are instructed to upload high-resolution images of government-issued IDs, and sometimes hold the ID next to their face for a "liveness check." This stolen PII is bundled and sold on dark web marketplaces or used to open mule bank accounts and register fraudulent shell companies. In the payout configuration phase, the platform prompts victims to enter banking credentials, credit card numbers, or UPI PINs under the guise of linking a payment method. The portal may also prompt installation of a "CAPTCHA Solver Tool" or browser extension — these are trojanized applications deploying keyloggers or banking malware. Victims not only lose their initial deposit but suffer severe identity compromise, potentially leading to unauthorized loans taken in their name. NCTAU specifically warns that KYC data collected by these platforms is passed to organized crime syndicates operating mule account networks.

**Keywords:** KYC fraud, identity theft, credential harvesting, dark web, mule accounts, trojanized extension, banking PIN, government ID

**Scam Type:** Identity Theft  
**Fraud Category:** Data Harvesting  
**Attack Stage:** Registration → KYC Verification → Credential Theft → Identity Fraud  
**Attack Vector:** Malicious Web Portal, Trojanized Software  
**Communication Channel:** Fake Web Portals  
**Technology Used:** Fake KYC forms, Keyloggers, Phishing Forms  

**Psychological Triggers:**
- Authority compliance with fake KYC demands
- Desire for payout compelling compliance
- False sense of security after initial investment

**Victim Profile:** Individuals who have already paid into the fake job and are eager to receive their first payout.

**Detection Signals:**
- Unusually invasive personal data requests for a simple typing job
- Prompts to install unverified software to speed up the task

**Red Flags:**
- The platform asks for your banking PIN or password to verify the account
- Mandatory upload of government IDs to an anonymous, unregistered website
- The provided CAPTCHA tool triggers antivirus warnings
- Domain age check shows the website is only days or weeks old

**Prevention Steps:**
1. Do not share government IDs or sensitive documents with unverified online platforms
2. Never enter your banking PIN, password, or OTP on a job portal
3. Ensure your browser and antivirus software are up-to-date to block malicious extensions
4. Check the domain age of the portal using WHOIS — scam sites are typically very recently registered
5. Monitor your credit report if you suspect your ID has been compromised
6. Use Aadhaar masking to protect your complete Aadhaar number when sharing any ID

**Recovery Steps:**
1. Contact your bank immediately to secure your accounts if you entered financial details
2. File a report for identity theft with local law enforcement
3. Report to cybercrime.gov.in with all platform details and transaction screenshots

**Official Guidance:** "Never submit government identification or sensitive banking credentials to unverified third-party job portals, as this data is highly prized by cybercriminal syndicates for identity fraud." — NCTAU TAU/ADV/004

**Questions This Chunk Answers:**
- Can CAPTCHA jobs steal my identity?
- Why do fake job sites ask for my ID and banking PIN?
- What should I do if I uploaded my ID to a scam website?
- How do fake job portals sell my data?

**Embedding Priority:** HIGH  
**Tags:** identity-theft, KYC-fraud, credential-harvesting, malware, NCTAU

---

### KO-ANDROID-001
**Chunk ID:** KO-ANDROID-001  
**Parent Topic:** Mobile Device Threats  
**Subtopic:** Android Malware  
**Title:** Android GOD Mode — Accessibility Service Abuse for Complete Device Compromise  
**Chunk Number:** 1  
**Total Chunks:** 3  
**Source Documents:** ADVISORY TAU-ADV-012- Android GOD Mode Advisory.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Attackers exploit Android's Accessibility Services to gain GOD Mode control, allowing silent OTP interception, screen reading, and autonomous fraudulent bank transfers.

**Detailed Context:** The GOD Mode attack leverages Android's Accessibility Service, a feature designed to assist users with disabilities by reading screen content and interacting with the UI on their behalf. Cybercriminals distribute malicious APKs masked as benign applications — PDF readers, utility apps, or fake banking updates — through third-party app stores or phishing links via SMS. Once installed, the malware immediately prompts the user to grant Accessibility permissions using deceptive overlays or falsely claiming the permission is required for a security scan. Upon receiving Accessibility rights, the malware achieves GOD Mode (total device compromise). It can silently grant itself additional permissions — reading SMS, accessing contacts, and managing device administration. The malware operates stealthily, monitoring the foreground application. When the victim opens a targeted banking or cryptocurrency app, the malware deploys an invisible overlay (webview) to capture keystrokes and login credentials. Furthermore, the malware can intercept 2FA OTPs delivered via SMS. In advanced iterations, the malware executes an Automated Transfer System (ATS) attack: using Accessibility rights, it autonomously navigates the banking app, inputs stolen credentials, pastes the intercepted OTP, and initiates a fund transfer to a mule account — all while dimming the screen or showing a fake System Update screen to hide its activities. NCTAU Advisory TAU/ADV/012 specifically warns that GOD Mode malware is distributed via fake loan apps and fake customer service applications in India.

**Keywords:** GOD Mode, Accessibility Services, ATS, screen overlay, malicious APK, OTP interception, TAU-ADV-012, Android banking malware

**Scam Type:** Malware Infection  
**Fraud Category:** Account Takeover (ATO)  
**Attack Stage:** APK Delivery → Permission Escalation → Silent Monitoring → Automated Fraud  
**Attack Vector:** Malicious APK, Smishing  
**Communication Channel:** SMS, Telegram, Third-party App Stores  
**Technology Used:** Android Accessibility Services, Overlay Attacks, ATS, APK sideloading  

**Psychological Triggers:**
- Urgency via fake system alerts demanding permission grant
- Trust in utility app appearance
- Fear triggered by fake security warnings

**Victim Profile:** Android users who sideload applications outside the Google Play Store or click on unverified SMS links.

**Detection Signals:**
- Device screen randomly dims or locks while applications open in the background
- Apps persistently requesting Accessibility permissions despite being denied
- Unexpected OTPs arriving for transactions not initiated by the user

**Red Flags:**
- A generic utility app requesting full access to read the screen and control the device
- Unexplained battery drain and device overheating
- Receiving bank OTPs for transactions you did not initiate

**Prevention Steps:**
1. Never grant Accessibility Services permissions to unknown or unverified applications
2. Only install applications from the official Google Play Store — avoid sideloading APKs
3. Keep Google Play Protect enabled at all times to scan for malicious apps
4. Do not click on links in unsolicited SMS or WhatsApp messages claiming your account is blocked
5. Review app permissions regularly and revoke unnecessary Accessibility and SMS reading access
6. Verify an app's download count and reviews before installation

**Recovery Steps:**
1. Reboot the device in Safe Mode to disable third-party apps, then locate and uninstall the malicious application
2. Change all banking and email passwords from a different, secure device immediately
3. Report to 1930 and your bank's fraud helpline

**Official Guidance:** "Users must exercise extreme caution when granting Accessibility permissions; malicious apps use this feature to completely hijack the device, steal credentials, and empty bank accounts without user interaction." — NCTAU TAU/ADV/012

**Questions This Chunk Answers:**
- What is Android GOD Mode malware?
- How do hackers use Android Accessibility Services to steal money?
- How can I stop a malicious app from reading my screen and OTPs?
- What is an ATS (Automated Transfer System) attack on Android?

**Embedding Priority:** HIGHEST  
**Tags:** android, malware, accessibility-services, GOD-mode, ATS, OTP-interception, NCTAU, TAU-ADV-012

---

### KO-ANDROID-002
**Chunk ID:** KO-ANDROID-002  
**Parent Topic:** Mobile Device Threats  
**Subtopic:** Android Malware  
**Title:** Banking Trojans on Android — Credential Theft via Screen Overlays  
**Chunk Number:** 2  
**Total Chunks:** 3  
**Source Documents:** BankingTrojans(Malware)stealingconfidentialinformationtodefraudcitizens.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** April 21, 2022  
**Trust Score:** 10/10  

**Summary:** Android Banking Trojans such as Sharkbot, Escobar, and Zbot disguise themselves as legitimate apps, deploying screen overlays to harvest banking credentials and bypass multi-factor authentication.

**Detailed Context:** Modern Android Banking Trojans including Sharkbot, Escobar, Anubis, Hydra, Zbot, and Trickbot represent a severe threat to mobile banking. These trojans are typically distributed via droppers — seemingly clean apps published on the Google Play Store that fetch the malicious payload only after installation — or through fake customer service interactions where a support agent instructs the victim to download a troubleshooting app. Once active, the trojan establishes communication with a Command and Control (C2) server and downloads specific HTML/JavaScript injects tailored to the victim's installed banking applications. When the user launches a targeted banking app, the trojan detects the app's package name and instantly draws a pixel-perfect fake login screen over the legitimate app. The victim inputs their username and password into this overlay, transmitting credentials directly to the attackers. To circumvent MFA, the trojan uses SMS interception capabilities to steal OTPs. Advanced variants utilize VNC (Virtual Network Computing) modules to stream the device's screen to the attacker in real-time, allowing them to view Google Authenticator codes and remotely control the device to authorize fraudulent transactions. I4C specifically identified Sharkbot as capable of conducting automatic money transfers using ATS (Automated Transfer System) functionality.

**Keywords:** Banking Trojan, Sharkbot, Escobar, Anubis, Zbot, Dropper, Screen Overlay, C2 Server, VNC, SMS interception, ATS, I4C

**Scam Type:** Malware Infection  
**Fraud Category:** Credential Theft, Financial Fraud  
**Attack Stage:** Dropper Installation → C2 Communication → Overlay Injection → Credential Theft → Fund Transfer  
**Attack Vector:** Play Store Droppers, Fake Customer Support  
**Communication Channel:** Fake Apps, Phone Calls  
**Technology Used:** Overlay Injects, C2 Servers, VNC Modules, ATS  

**Psychological Triggers:**
- Trust in official app stores
- Panic induced by fake customer support calls
- Deception via identical UI overlays

**Victim Profile:** General mobile banking users, particularly those seeking customer support via search engines or social media.

**Detection Signals:**
- Banking apps look slightly different or take longer to load
- Unknown apps appearing in the device administration list
- Unexpected temporary holds or small test transactions on bank accounts

**Red Flags:**
- Customer support agents insisting on installation of an app to fix an issue
- The phone repeatedly prompts you to make an unknown app the default SMS handler
- Banking app requesting credentials when it normally uses biometric login

**Prevention Steps:**
1. Never install remote desktop or troubleshooting apps at the behest of someone on the phone
2. Verify the publisher name and reviews carefully before downloading any apps
3. Use a robust mobile antivirus solution to detect known banking trojan signatures
4. Rely on biometric authentication for banking apps — harder for overlays to bypass
5. Regularly monitor bank statements for unauthorized activity and enable transaction alerts
6. Never grant an app the ability to read SMS or draw over other apps unless absolutely necessary

**Recovery Steps:**
1. Perform a complete factory reset of the device if an advanced banking trojan is suspected
2. Notify your bank immediately to freeze accounts and dispute fraudulent transfers
3. Report to 1930 and cybercrime.gov.in

**Official Guidance:** "Banking trojans rely on deceptive overlays and SMS interception; users must scrutinize any application requesting SMS or Screen Overlay permissions." — I4C Advisory

**Questions This Chunk Answers:**
- How do Android banking trojans steal passwords?
- What is an overlay attack on an Android phone?
- How can attackers bypass OTP using banking malware?
- What is Sharkbot malware?

**Embedding Priority:** HIGH  
**Tags:** android, banking-trojan, overlay-attack, OTP-theft, Sharkbot, Escobar, I4C, malware

---

### KO-ANDROID-003
**Chunk ID:** KO-ANDROID-003  
**Parent Topic:** Mobile Device Threats  
**Subtopic:** Crypto Wallet Fraud  
**Title:** Fake Trust Wallet and Crypto Wallet Apps — Seed Phrase Theft  
**Chunk Number:** 3  
**Total Chunks:** 3  
**Source Documents:** MJ-ADVISORY TAU-ADV-013- Trust Wallet -Final V4.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9/10  

**Summary:** Cybercriminals distribute fake versions of Trust Wallet and other crypto wallets via phishing campaigns to intercept seed phrases and instantly drain all digital assets.

**Detailed Context:** The counterfeit cryptocurrency wallet scam targets the booming DeFi sector. Attackers clone the UI of Trust Wallet and other non-custodial wallets, distributing malicious APKs through phishing emails, fake airdrop campaigns on X (Twitter), and malicious Telegram groups. The phishing campaigns claim users must update their wallet to comply with new regulations or to claim free tokens. When the victim installs the counterfeit Trust Wallet application and chooses to Import an existing wallet, they are prompted to enter their 12 or 24-word recovery seed phrase. Instead of storing this phrase locally, the malicious app instantly transmits the seed phrase to a remote attacker-controlled database via an API call. Once the seed phrase is captured, automated scripts instantly import the wallet and execute transactions to drain all native tokens (ETH, BNB) and ERC-20/BEP-20 tokens. Funds are immediately funneled through decentralized mixers or swapped across multiple blockchains using cross-chain bridges, making recovery virtually impossible. NCTAU Advisory TAU/ADV/013 specifically warns about fake Trust Wallet APKs circulating via Telegram with modified BEP-20 smart contract approval functions that drain wallets silently even after a single dApp interaction approval.

**Keywords:** Trust Wallet, seed phrase, malicious APK, fake wallet, crypto drainer, DeFi, BEP-20, airdrop, NCTAU, TAU-ADV-013

**Scam Type:** Cryptocurrency Scam  
**Fraud Category:** Phishing / Malware  
**Attack Stage:** Phishing Link → Fake App Installation → Seed Phrase Capture → Asset Draining  
**Attack Vector:** Fake Airdrops, Phishing Emails, Telegram  
**Communication Channel:** Telegram, Twitter, Email  
**Technology Used:** Malicious APK, Automated Drainer Scripts, Smart Contract Exploits  

**Psychological Triggers:**
- Greed via promises of free airdrops
- Fear of Missing Out (FOMO) on token distributions
- Urgency via fake regulatory compliance deadlines

**Victim Profile:** Cryptocurrency investors, particularly novices participating in DeFi and token airdrops.

**Detection Signals:**
- Airdrop promotions requiring download of a specific wallet APK from a link
- The wallet app is not available on the official Google Play Store but hosted on a third-party site

**Red Flags:**
- Directed to download Trust Wallet via a direct link rather than the official store
- App asks for seed phrase immediately upon opening without explaining security practices
- URL hosting the download has typosquatted domain (e.g., trustwalllet.com)

**Prevention Steps:**
1. Only download cryptocurrency wallets directly from the official developer's website or verified App Store/Play Store
2. Never type your 12 or 24-word seed phrase into any app downloaded from a social media link
3. Be highly skeptical of free airdrops requiring wallet updates or authentication
4. Bookmark official crypto tools to avoid search engine phishing
5. Use a hardware wallet (Ledger, Trezor) for storing significant cryptocurrency amounts
6. Regularly revoke unnecessary smart contract approvals using tools like revoke.cash

**Recovery Steps:**
1. If seed phrase was entered, immediately create a new wallet and transfer remaining funds (automated drainers are extremely fast)
2. Report to cybercrime.gov.in and cryptocurrency tracking organizations

**Official Guidance:** "Your seed phrase is the master key to your funds; a legitimate wallet provider will never ask you to input your seed phrase on a website or an unverified application." — NCTAU TAU/ADV/013

**Questions This Chunk Answers:**
- How do fake Trust Wallet apps steal cryptocurrency?
- Why should I not download crypto wallets from Telegram links?
- What happens if I type my seed phrase into a fake app?
- What is a crypto drainer?

**Embedding Priority:** HIGH  
**Tags:** crypto, Trust-Wallet, seed-phrase, drainer, fake-app, NCTAU, TAU-ADV-013, DeFi

---

### KO-IOS-001
**Chunk ID:** KO-IOS-001  
**Parent Topic:** Mobile Device Threats  
**Subtopic:** iOS Malware  
**Title:** Malicious Sideloading on iOS via Enterprise Certificates  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** iOS-Apple-Malicious-Side-Loading-Advisory.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Attackers abuse Apple's Enterprise Developer Program to sideload malicious fake trading and banking apps onto non-jailbroken iOS devices by tricking users into manually trusting malicious certificates.

**Detailed Context:** While iOS is traditionally a closed ecosystem, cybercriminals exploit Apple's Enterprise Developer Program to bypass App Store protections. This program allows corporations to distribute proprietary internal apps to employees without public App Store review. Scammers create phishing campaigns offering cracked premium apps, game cheats, or exclusive investment platforms. Victims are directed to a malicious webpage and instructed to download an iOS Configuration Profile. Upon clicking download, iOS prompts the user to install the profile. The social engineering guides the victim through iOS Settings → General → VPN & Device Management to manually Trust the malicious developer certificate. Once the certificate is trusted, the malicious application is sideloaded. Because it is signed with a valid enterprise certificate, iOS allows it to run freely. These sideloaded apps masquerade as cryptocurrency exchanges or banking portals, executing phishing attacks to harvest credentials, intercept authentication tokens, and access sensitive device data. This technique completely undermines iOS's fundamental sandboxing security model. NCTAU warns that this method is actively exploited by pig butchering syndicates operating from Southeast Asia to target Indian investors.

**Keywords:** iOS sideloading, Enterprise Developer Certificate, MDM, Configuration Profile, sandboxing bypass, pig butchering, NCTAU

**Scam Type:** Malware Infection  
**Fraud Category:** Device Compromise / Investment Fraud  
**Attack Stage:** Phishing Page → Profile Installation → Certificate Trust → Data Exfiltration  
**Attack Vector:** Web Phishing, Malicious Profiles  
**Communication Channel:** Safari, Social Media Ads, WhatsApp  
**Technology Used:** Apple Enterprise Certificates, iOS Configuration Profiles  

**Psychological Triggers:**
- Desire for free or premium content not on App Store
- Illusion of VIP exclusivity
- Trust in detailed step-by-step installation instructions

**Victim Profile:** iOS users seeking modified apps, free premium content, or lured by unregulated investment platforms.

**Detection Signals:**
- Websites asking to install a Configuration Profile to download an app
- Instructions requiring navigation to Settings → General → VPN & Device Management

**Red Flags:**
- App cannot be found on the official Apple App Store
- Installation requires approving a third-party Enterprise Certificate in device settings
- App immediately requests invasive permissions upon opening

**Prevention Steps:**
1. Never install apps outside of the official Apple App Store
2. Do not install unknown Configuration Profiles or Mobile Device Management profiles
3. Ignore any tutorial instructing you to Trust an Enterprise Developer in iOS Settings
4. Keep iOS software updated to the latest version
5. Regularly check Settings → General → VPN & Device Management for unauthorized profiles
6. Report suspicious profiles to Apple at reportaphish@apple.com

**Recovery Steps:**
1. Navigate to Settings → General → VPN & Device Management and delete any unrecognized Configuration Profiles
2. Delete the sideloaded application and restart the device

**Official Guidance:** "Trusting a third-party Enterprise Developer Certificate overrides Apple's built-in security protections, allowing unvetted and potentially malicious code to execute on your device." — NCTAU iOS Sideloading Advisory

**Questions This Chunk Answers:**
- Can iPhones get viruses from downloading apps from Safari?
- What does it mean to trust an Enterprise Developer on iOS?
- How do scammers sideload apps on iPhones without jailbreaking?
- Is it safe to install an app that asks me to go into iPhone settings?

**Embedding Priority:** HIGH  
**Tags:** iOS, sideloading, enterprise-certificate, MDM, phishing, NCTAU

---

### KO-IOS-002
**Chunk ID:** KO-IOS-002  
**Parent Topic:** Mobile Device Threats  
**Subtopic:** iOS Malware  
**Title:** Pig Butchering via iOS MDM Profiles — Full Device Control for Investment Fraud  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** iOS-Apple-Malicious-Side-Loading-Advisory.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Pig butchering syndicates use Mobile Device Management profiles to install fake trading apps on iPhones, gaining remote device control to display fabricated profits and block withdrawals.

**Detailed Context:** Pig Butchering (Sha Zhu Pan) scams on iOS have evolved to heavily utilize malicious sideloading via MDM profiles. After weeks of building a romantic or platonic relationship via dating apps or WhatsApp, the scammer introduces a highly lucrative exclusive cryptocurrency trading platform. Because Apple's App Store enforces strict reviews against scam financial apps, the scammer sends a direct link to download the platform. To install this fake trading platform, the victim must install an MDM profile. MDM profiles were designed for corporate IT departments to manage employee devices remotely. By installing the scammer's MDM profile, the victim inadvertently hands over significant administrative control of their iPhone — including the ability to wipe the device remotely, enforce password policies, and deploy or remove applications. The primary goal is to install a fraudulent trading app displaying fabricated immense profits (fattening the pig). The app can be remotely updated to simulate market crashes or display fake tax demands when withdrawal is attempted. When the victim runs out of money, the scammer disappears and may use the MDM profile to wipe traces from the device. NCTAU warns that these operations are run by Chinese-language organized crime syndicates with Indian-language operators targeting Indian nationals via matrimonial apps and WhatsApp.

**Keywords:** Pig butchering, Sha Zhu Pan, MDM profile, iOS, fake trading app, remote wipe, organized crime, Indian investors

**Scam Type:** Investment Scam  
**Fraud Category:** Romance/Investment Hybrid (Pig Butchering)  
**Attack Stage:** Grooming → MDM Installation → Fake Trading → Fund Draining → Disappearance  
**Attack Vector:** Dating Apps, WhatsApp, Malicious MDM Links  
**Communication Channel:** WhatsApp, Telegram, Tinder, Matrimonial Apps  
**Technology Used:** Mobile Device Management (MDM), Fake Trading Interfaces  

**Psychological Triggers:**
- Romantic affection and manufactured trust
- Greed and FOMO on high returns
- Authority (MDM looks like an official Apple setting)

**Victim Profile:** Lonely individuals, recent divorcees, or novice investors targeted on dating and matrimonial apps.

**Detection Signals:**
- A romantic interest rapidly shifting conversation to cryptocurrency or forex trading
- Receiving an installation link for a trading platform not on the App Store

**Red Flags:**
- Being asked to install an MDM or Configuration Profile for a private trading club
- Trading app shows exponential returns with zero market losses
- Customer support operates exclusively via WhatsApp or Telegram
- Withdrawal demands a tax payment or clearance fee

**Prevention Steps:**
1. Never mix romance with investment advice from people met only online
2. Refuse any request to install an MDM profile on your personal device
3. Verify trading platform legitimacy through SEBI or RBI registries
4. Never download apps from direct links sent via messaging platforms
5. Be suspicious of guaranteed high returns on cryptocurrency investments
6. Check if the investment platform is registered with SEBI at sebi.gov.in

**Recovery Steps:**
1. Immediately remove the malicious MDM profile via Settings → General → VPN & Device Management
2. Cease all contact with the scammer, do not pay any withdrawal taxes, and report to 1930 and cybercrime.gov.in

**Official Guidance:** "Installing an unverified MDM profile effectively surrenders administrative control of your device to a third party, facilitating severe financial and data loss." — NCTAU iOS Sideloading Advisory

**Questions This Chunk Answers:**
- How do Pig Butchering scams work on iPhones?
- Why do fake crypto apps ask to install a profile on iOS?
- Can scammers control my iPhone if I install an MDM profile?
- How do I know if a trading app is fake?

**Embedding Priority:** HIGHEST  
**Tags:** iOS, pig-butchering, MDM, investment-scam, romance-scam, Sha-Zhu-Pan, NCTAU

---

### KO-BOSS-001
**Chunk ID:** KO-BOSS-001  
**Parent Topic:** Corporate Fraud  
**Subtopic:** CEO/Boss Impersonation  
**Title:** Business Email Compromise (BEC) — CEO Fraud and Wire Transfer Scam  
**Chunk Number:** 1  
**Total Chunks:** 3  
**Source Documents:** ADVISORY-TAU-ADV-0XX-BOSS-newFinal.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Attackers spoof or compromise executive email accounts to urgently request wire transfers or gift card purchases from subordinate employees, bypassing standard authorization procedures.

**Detailed Context:** The Business Email Compromise (BEC) Boss Scam relies heavily on organizational hierarchy and authority bias. The attack begins with meticulous reconnaissance via LinkedIn and company websites to identify the CEO, CFO, and finance/HR department employees. The attacker then either compromises an executive's actual email account via phishing, or registers a lookalike domain (e.g., CEO@company-inc.com vs CEO@company.com) to spoof the executive. The attacker sends an email to the target employee marked URGENT or CONFIDENTIAL. The narrative involves a time-sensitive secret acquisition, paying an overdue vendor invoice to avoid penalties, or purchasing Apple/Google Play gift cards for a surprise employee reward. The email explicitly instructs bypassing standard payment authorization protocols due to urgency and secrecy. To prevent verification, the attacker claims they are in a meeting or on a flight, instructing the employee to reply only via email. Funds are wired into a network of offshore mule accounts or gift card codes are redeemed and laundered through cryptocurrency exchanges. NCTAU Advisory TAU/ADV/0XX documents BEC losses in India exceeding ₹200 crore across multiple corporate victims in 2024-2025, with the IT and manufacturing sectors most targeted.

**Keywords:** BEC, Business Email Compromise, CEO Fraud, Wire Transfer, Lookalike Domain, Gift Card Scam, NCTAU, TAU-ADV-0XX

**Scam Type:** Corporate Fraud  
**Fraud Category:** Impersonation, Social Engineering  
**Attack Stage:** Reconnaissance → Email Spoofing → Urgent Request → Financial Transfer  
**Attack Vector:** Email Phishing, Lookalike Domains  
**Communication Channel:** Corporate Email  
**Technology Used:** Domain Spoofing, OSINT, Email Spoofing Tools  

**Psychological Triggers:**
- Authority bias — obeying the CEO
- Urgency — fear of causing a business failure
- Secrecy — flattery of being trusted with confidential task

**Victim Profile:** Finance managers, payroll clerks, and executive assistants who have authority to authorize payments.

**Detection Signals:**
- Emails from executives using external email addresses or misspelled corporate domains
- Sudden, out-of-character requests for large wire transfers outside normal vendor channels

**Red Flags:**
- Boss insists you cannot call them to verify the request (in a meeting)
- Requests to purchase consumer gift cards for corporate purposes
- Email uses high-pressure language demanding immediate action
- The sender's email domain is slightly different from the company's actual domain

**Prevention Steps:**
1. Implement mandatory phone call confirmation for all wire transfers regardless of requester's title
2. Configure email gateways to flag emails from outside the organization with external sender warnings
3. Register common lookalike domains to prevent attackers from using them
4. Train employees to hover over sender names to verify the actual email address
5. Establish a culture where employees feel safe questioning urgent financial requests
6. Enforce dual-authorization (two people) for all large transactions

**Recovery Steps:**
1. Immediately contact the sending bank's fraud department to request a wire recall
2. Report to 1930 and FBI's IC3 immediately — rapid reporting increases the chance of freezing funds

**Official Guidance:** "Organizations must enforce strict out-of-band verification procedures for financial transactions; relying solely on email authorization is a critical vulnerability against BEC attacks." — NCTAU TAU/ADV/0XX

**Questions This Chunk Answers:**
- What is CEO fraud or Business Email Compromise?
- Why would my boss email me asking to buy gift cards?
- How do scammers fake a CEO's email address?
- What is a lookalike domain attack?

**Embedding Priority:** HIGHEST  
**Tags:** BEC, CEO-fraud, corporate, email-spoofing, gift-cards, NCTAU, wire-transfer

---

### KO-BOSS-002
**Chunk ID:** KO-BOSS-002  
**Parent Topic:** Corporate Fraud  
**Subtopic:** CEO/Boss Impersonation  
**Title:** WhatsApp Executive Impersonation — Boss Scam via Instant Messaging  
**Chunk Number:** 2  
**Total Chunks:** 3  
**Source Documents:** ADVISORY-TAU-ADV-0XX-BOSS-newFinal.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Fraudsters scrape executive photos from LinkedIn to create fake WhatsApp profiles and text employees with urgent financial demands, claiming their primary number is unavailable.

**Detailed Context:** Adapting beyond traditional email, cybercriminals heavily use WhatsApp and SMS for executive impersonation. The attacker acquires a virtual VoIP number and sets the WhatsApp profile picture to a professional photo of the company's CEO or senior director, easily scraped from LinkedIn or corporate directories. The attacker texts a subordinate with a casual check-in: Are you at your desk? or Are you available? I need a quick favor. The attacker preemptively explains the unknown number by claiming they are using a personal device, a temporary travel phone, or experiencing network issues. Because the profile picture matches the executive, the employee is primed to trust the communication. Once the employee responds, the attacker pivots to the financial request — paying a new vendor via UPI, purchasing digital gift cards for client presentations, or executing a rapid bank transfer to secure a contract. The intimate and immediate nature of WhatsApp creates heightened urgency and bypasses corporate email security filters entirely. If the employee asks to call, the scammer declines, citing poor reception or an executive board meeting. NCTAU specifically warns that employee phone numbers are harvested from company websites, LinkedIn company pages, and data broker sites to enable highly targeted WhatsApp boss scams.

**Keywords:** WhatsApp scam, VoIP, executive impersonation, LinkedIn scraping, urgent favor, NCTAU, boss scam

**Scam Type:** Corporate Fraud  
**Fraud Category:** Impersonation, Social Engineering  
**Attack Stage:** Profile Scraping → WhatsApp Messaging → Eliciting Compliance → Financial Transfer  
**Attack Vector:** WhatsApp, SMS, VoIP Numbers  
**Communication Channel:** WhatsApp, SMS  
**Technology Used:** Virtual Numbers, OSINT, LinkedIn  

**Psychological Triggers:**
- Authority and deference to leadership
- Desire to be helpful and responsive to executives
- False familiarity via instant messaging

**Victim Profile:** Mid-level employees, HR staff, and junior finance members whose contact details are publicly visible.

**Detection Signals:**
- Receiving a WhatsApp message from an unknown number featuring the boss's profile picture
- Casual greetings followed rapidly by a specific financial request

**Red Flags:**
- The boss claims they lost their phone or are using a temporary number
- Refusal to answer a quick phone call to verify the request
- The tone of the message does not match the executive's usual communication style

**Prevention Steps:**
1. Never act on financial requests received via WhatsApp or personal SMS
2. Always verify by calling the executive on their known, official phone number
3. Educate staff that executives will never ask employees to use personal funds for corporate expenses via text
4. Restrict public visibility of organizational charts and employee contact details
5. Implement a strict no-financial-transactions-via-instant-messaging corporate policy
6. Add new contacts with verified names before engaging with any new WhatsApp number

**Recovery Steps:**
1. Block the fraudulent number on WhatsApp and report the profile within the app
2. Alert IT department and all staff that an active impersonation campaign is targeting the company

**Official Guidance:** "The presence of a known executive's photo on a WhatsApp profile from an unknown number is highly suspicious and should always trigger immediate out-of-band verbal verification." — NCTAU TAU/ADV/0XX

**Questions This Chunk Answers:**
- Why is my boss texting me from a different number?
- Can scammers use my boss's picture on WhatsApp?
- What should I do if my CEO texts me asking for a favor?
- How do fraudsters find employee phone numbers?

**Embedding Priority:** HIGH  
**Tags:** WhatsApp, CEO-fraud, SMS-scam, impersonation, mobile, NCTAU

---

### KO-BOSS-003
**Chunk ID:** KO-BOSS-003  
**Parent Topic:** Corporate Fraud  
**Subtopic:** CEO/Boss Impersonation  
**Title:** Deepfake Audio in Corporate Fraud — AI Voice Cloning to Authorize Wire Transfers  
**Chunk Number:** 3  
**Total Chunks:** 3  
**Source Documents:** ADVISORY-TAU-ADV-0XX-BOSS-newFinal.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Attackers use AI voice cloning technology to create convincing deepfake audio of a CEO's voice to authorize fraudulent wire transfers by phone, bypassing verbal verification defenses.

**Detailed Context:** The most sophisticated evolution of the Boss Scam uses artificial intelligence to clone an executive's voice. Cybercriminals harvest audio samples of the CEO from public appearances, YouTube interviews, quarterly earnings calls, or podcasts. Using advanced machine learning software, they train a voice model capable of generating new speech that perfectly matches the CEO's tone, cadence, and accent — requiring as little as 3-5 seconds of audio in modern AI systems. During the attack, the fraudster calls the finance director or a branch manager. The deepfake audio can be pre-recorded snippets or generated in real-time. The cloned voice explicitly authorizes a large immediate transfer to a new supplier or secret acquisition target. The high fidelity of the cloned voice overcomes the standard defense of verbal verification, as the employee genuinely believes they are speaking to their boss. To prevent complex questions that the AI cannot handle, attackers simulate poor connection quality, background noise (like an airport), or aggressively cut the conversation short citing extreme time pressure. This method has successfully bypassed multi-million dollar corporate defenses by weaponizing the very verification method (phone call) that security teams recommend. NCTAU warns that voice cloning technology is now commercially available at very low cost and is being used by fraud syndicates targeting Indian corporate finance teams.

**Keywords:** Deepfake audio, voice cloning, AI fraud, vishing, CEO impersonation, earnings call, NCTAU, TAU-ADV-0XX

**Scam Type:** Corporate Fraud  
**Fraud Category:** Impersonation, AI Fraud  
**Attack Stage:** Audio Harvesting → AI Model Training → Vishing Call → Financial Transfer  
**Attack Vector:** Telephone calls, Voicemails  
**Communication Channel:** Phone, Voicemail  
**Technology Used:** Generative AI, Voice Cloning Software, Caller ID Spoofing  

**Psychological Triggers:**
- Shock and intimidation of speaking directly to the CEO
- Trust in sensory evidence (recognizing the voice)
- Urgency created by artificial time constraints

**Victim Profile:** Senior finance personnel and executives who have authority to bypass standard protocols for major transactions.

**Detection Signals:**
- An unexpected phone call from an executive requesting a massive fund transfer
- The caller ignores specific conversational prompts or repeats phrases awkwardly

**Red Flags:**
- The voice sounds slightly robotic, lacks emotion, or has unnatural pauses
- The caller insists on maintaining secrecy and bypassing dual-authorization processes
- The phone number is spoofed or blocked

**Prevention Steps:**
1. Establish a corporate safe word or challenge-response question for high-value transactions
2. Enforce strict non-bypassable technical controls (dual-key authorization) for all transfers over a threshold
3. Be skeptical of urgent unusual requests even if the voice sounds authentic
4. Hang up and call the executive back on their known internal extension
5. Limit public availability of high-quality audio recordings of corporate leadership
6. Train employees that NO legitimate CEO will ever demand immediate transfers without written confirmation

**Recovery Steps:**
1. Immediately contact the receiving and sending financial institutions to halt the wire transfer
2. Notify law enforcement noting the use of deepfake technology

**Official Guidance:** "Voice verification is no longer foolproof; organizations must implement robust, multi-person authorization workflows that cannot be overridden by verbal commands alone." — NCTAU TAU/ADV/0XX

**Questions This Chunk Answers:**
- Can scammers clone my boss's voice using AI?
- What is a deepfake audio scam in corporate environments?
- How can we stop deepfake voice fraud for wire transfers?
- What is AI voice cloning fraud?

**Embedding Priority:** HIGH  
**Tags:** deepfake, AI-fraud, voice-cloning, vishing, CEO-fraud, NCTAU

---

### KO-DEEPFAKE-001
**Chunk ID:** KO-DEEPFAKE-001  
**Parent Topic:** AI and Synthetic Media Threats  
**Subtopic:** Deepfake Fraud  
**Title:** Deepfake Video — Sextortion and Live Video Call Impersonation  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** ADVISORY TAU-ADV-016-3.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** AI deepfake technology is weaponized for sextortion by generating fake compromising videos from public photos, and for real-time video call impersonation to conduct financial fraud.

**Detailed Context:** Deepfake video technology has been rapidly weaponized by cybercriminals for both targeted extortion and sophisticated social engineering. In deepfake sextortion, attackers scrape benign photos from public social media profiles and use AI software to superimpose the victim's face onto explicit material. The attacker then contacts the victim threatening to distribute the fabricated video to family, employer, and social network unless a cryptocurrency ransom is paid immediately. In corporate or financial settings, deepfake video is used to bypass biometric security or conduct high-level impersonation. Attackers use real-time deepfake rendering tools combined with virtual camera software to appear as a trusted executive, celebrity, or government official during live Zoom, Teams, or Skype video conferences. During these calls, the deepfake avatar requests sensitive data, authorizes fraudulent transactions, or promotes cryptocurrency scams. The rendering often struggles with rapid head movements or complex lighting, prompting the attacker to claim a bad webcam or low bandwidth. NCTAU Advisory TAU/ADV/016-3 specifically documents a rising trend of AI-generated KYC bypass attacks where deepfake video is used to fool banking liveness detection systems, enabling fraudsters to open accounts in victim identities.

**Keywords:** Deepfake video, synthetic media, sextortion, virtual camera, real-time rendering, video conference fraud, KYC bypass, TAU-ADV-016

**Scam Type:** Extortion / Impersonation  
**Fraud Category:** AI Fraud, Synthetic Media  
**Attack Stage:** Image/Video Scraping → Video Generation → Blackmail or Live Impersonation  
**Attack Vector:** Video Calls, Messaging Apps, Email Blackmail  
**Communication Channel:** Zoom, Teams, WhatsApp, Email  
**Technology Used:** Generative AI, Virtual Webcams, DeepFaceLive, GAN models  

**Psychological Triggers:**
- Extreme panic and shame in sextortion cases
- Absolute trust — seeing is believing in video calls
- Fear of reputational damage to family and career

**Victim Profile:** Individuals with public social media profiles, corporate employees attending virtual meetings, banking customers undergoing KYC.

**Detection Signals:**
- Receiving a compromising video of yourself that you know was never recorded
- A video caller who refuses to turn their head or make sudden movements
- Unnatural blurring or flickering around the face and neck during a video call

**Red Flags:**
- Audio is slightly out of sync with lip movements
- The person on video asks for immediate unusual financial actions
- Deepfake sextortion email arrives with a screenshot of a fabricated video as proof

**Prevention Steps:**
1. Restrict privacy settings on social media to prevent unauthorized scraping of personal photos
2. Ask the person on a video call to turn their head in profile or wave their hand in front of their face — deepfake algorithms struggle with occlusion
3. Establish out-of-band verification methods to confirm requests made on video calls
4. Do not pay ransoms for deepfake sextortion — paying leads to further demands
5. Educate employees about real-time deepfake video technology capabilities
6. Use enterprise video platforms with end-to-end encryption and verified identity integration

**Recovery Steps:**
1. Document the extortion threats and report deepfake content to the hosting platform for removal
2. File a report with local law enforcement and cybercrime divisions regarding the blackmail attempt
3. Report to cybercrime.gov.in and call 1930 for financial fraud cases

**Official Guidance:** "Visual confirmation on a video call is no longer sufficient for high-stakes authorization; employees must look for visual artifacts and utilize secondary verification channels." — NCTAU TAU/ADV/016-3

**Questions This Chunk Answers:**
- What is deepfake sextortion and how does it work?
- Can scammers fake my face on a video call?
- How do I detect if someone on a video call is using a deepfake?
- What should I do if I receive a blackmail message with a fake video of me?

**Embedding Priority:** HIGH  
**Tags:** deepfake, AI-fraud, sextortion, video-impersonation, KYC-bypass, NCTAU, TAU-ADV-016

---

### KO-DEEPFAKE-002
**Chunk ID:** KO-DEEPFAKE-002  
**Parent Topic:** AI and Synthetic Media Threats  
**Subtopic:** Deepfake Fraud  
**Title:** AI-Powered KYC Bypass and Deepfake Detection Methods  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** ADVISORY TAU-ADV-016-3.pdf  
**Source Authority:** NCTAU / I4C  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Criminals use deepfake face-swapping to bypass banking KYC liveness checks for fraudulent account opening, and institutions must deploy AI-based anti-spoofing countermeasures.

**Detailed Context:** NCTAU Advisory TAU/ADV/016-3 documents an escalating threat where AI-generated deepfake video is specifically weaponized to defeat banking and fintech KYC (Know Your Customer) liveness detection systems. Modern digital account opening requires video-based liveness checks (blinking, head turning, smile) to verify that a real human is present. Fraudsters use real-time deepfake rendering tools to display a target victim's face (sourced from social media or data breaches) on their own face during the liveness check video stream, creating a synthetic face that passes the detection algorithm. This enables fraudsters to open bank accounts, apply for loans, and obtain credit cards in the victim's name without ever possessing their physical identity documents. These fraudulently opened accounts then serve as mule accounts for funneling proceeds of other cybercrimes. On the defensive side, institutions must deploy multi-modal anti-spoofing that includes 3D depth sensing, infrared liveness detection, and behavioral biometrics analysis that cannot be defeated by 2D video injection. NCTAU recommends that Indian banks implement RBI-compliant Video KYC protocols with additional anti-spoofing layers and that individuals immediately report unauthorized account opening to 1930 and the respective bank's fraud team.

**Keywords:** KYC bypass, liveness detection, deepfake face swap, fraudulent account opening, mule accounts, anti-spoofing, 3D depth sensing, NCTAU, TAU-ADV-016

**Scam Type:** Identity Fraud  
**Fraud Category:** AI Fraud / KYC Bypass  
**Attack Stage:** Victim Photo Sourcing → Deepfake Generation → KYC Submission → Fraudulent Account  
**Attack Vector:** Video KYC streams, Online banking portals  
**Communication Channel:** Online Banking, Fintech Apps  
**Technology Used:** Real-time face swapping, Virtual cameras, GAN models  

**Psychological Triggers:**
- Exploits trust institutions place in visual identity verification
- Victim is unaware their identity is being used

**Victim Profile:** Any individual whose photos are publicly available online, particularly those with clear facial photographs on social media.

**Detection Signals:**
- Receiving unexpected bank account opening confirmation messages for accounts not applied for
- Credit score alerts showing new loan or credit card inquiries not initiated by you

**Red Flags:**
- Bank notifies you of a new account you did not open
- Unexpected loan rejection letters citing existing debt from unknown accounts
- Alerts from CIBIL or credit bureaus showing new credit lines

**Prevention Steps:**
1. Set social media photos to private to reduce the pool of facial images available to deepfake attackers
2. Monitor CIBIL and other credit bureau reports regularly for unauthorized credit inquiries
3. Set up SMS alerts for all banking activity including new account openings
4. If you receive notification of an account you did not open, report it immediately to the bank and cybercrime.gov.in
5. Use banks that implement multi-modal anti-spoofing KYC (3D depth + behavioral biometrics)
6. Freeze your credit with CIBIL to prevent unauthorized account openings in your name

**Recovery Steps:**
1. Contact the bank immediately to freeze the fraudulently opened account and initiate an investigation
2. File a complaint with cybercrime.gov.in and RBI's Banking Ombudsman for unauthorized accounts

**Official Guidance:** "Citizens who receive alerts about accounts they did not open should immediately contact the bank's fraud helpline and report the incident to 1930." — NCTAU TAU/ADV/016-3

**Questions This Chunk Answers:**
- Can AI be used to open a bank account in my name?
- How do fraudsters bypass KYC liveness checks using deepfake?
- How do I know if someone opened a bank account in my name?
- What should I do if I find an account I did not open?

**Embedding Priority:** HIGH  
**Tags:** KYC-bypass, deepfake, AI-fraud, fraudulent-account, liveness-detection, NCTAU, RBI, CIBIL

---




### KO-RANSOMWARE-001
**Chunk ID:** KO-RANSOMWARE-001  
**Parent Topic:** Network Security and Ransomware  
**Subtopic:** NAS Device Exploitation  
**Title:** Ransomware Targeting NAS Devices at CA and Consulting Firms  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** Ransomware Group targeting NAS-Advisory.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** March 2, 2026  
**Trust Score:** 10/10  

**Summary:** Ransomware groups are systematically targeting Network Attached Storage (NAS) devices at Chartered Accountancy and consulting firms, leading to total data encryption and double extortion.

**Detailed Context:** The Indian Cyber Crime Coordination Centre (I4C) identified a significant surge in ransomware incidents specifically targeting Chartered Accountancy (CA) firms and consulting organizations across India. Ransomware groups are deliberately focusing on NAS devices because they function as centralized, on-premises private clouds for sharing critical business data — compromising them leads to devastating total losses of both primary data and localized backups. The modus operandi begins with reconnaissance, where attackers use automated scanning tools to identify internet-exposed NAS management interfaces. Initial access is gained by exploiting unpatched vulnerabilities, brute-forcing weak credentials, or taking advantage of missing Multi-Factor Authentication. Since NAS devices often run outdated firmware or possess default misconfigurations (QNAP, Synology, Western Digital being common targets), they provide easy entry points. Following initial access, threat actors move to data theft — exfiltrating sensitive client financial data and personal records before deploying ransomware. This culminates in double extortion: deployment of ransomware across all NAS volumes and backups, followed by a ransom demand accompanied by threats to publicly release the stolen highly regulated information. The resulting impacts include severe operational disruption, mandatory regulatory breach reporting under India's DPDP Act, and profound reputational damage. The advisory notes that CA firms are especially targeted because they hold sensitive client financial data across multiple corporates, maximizing extortion leverage.

**Keywords:** NAS, Ransomware, Double Extortion, I4C, Chartered Accountancy, Data Theft, Encryption, QNAP, Synology, DPDP Act, March 2026

**Scam Type:** Ransomware Attack  
**Fraud Category:** Corporate Cybercrime  
**Attack Stage:** Reconnaissance → Initial Access → Exfiltration → Encryption → Extortion  
**Attack Vector:** Internet-exposed NAS management interfaces  
**Communication Channel:** Automated scanning tools, Malicious payloads  
**Technology Used:** QNAP, Synology, NAS appliances, SMBv1  

**Psychological Triggers:**
- Fear of permanent data loss
- Urgency to restore business operations
- Panic over regulatory penalties under DPDP Act

**Victim Profile:** Chartered Accountancy firms, consulting organizations, and businesses relying on on-premises centralized NAS storage.

**Detection Signals:**
- Unusual automated scanning activity targeting NAS management ports
- Multiple failed login attempts on NAS administration interfaces
- Unexpected large outbound data transfers indicating exfiltration

**Red Flags:**
- NAS management interfaces exposed directly to the public internet
- Use of default administrative credentials or missing MFA
- Legacy protocols like FTP, Telnet, or SMBv1 enabled on the storage network

**Prevention Steps:**
1. Restrict NAS access to a strictly limited set of trusted IP addresses or internal networks
2. Enforce Multi-Factor Authentication (MFA) for all administrative and user access to NAS devices
3. Change all default passwords immediately and implement a strong password policy
4. Apply all available firmware and security patches from the NAS vendor without delay
5. Disable unused accounts, unnecessary services, and vulnerable legacy protocols (FTP, Telnet, SMBv1)
6. Never expose NAS management interfaces directly to the internet — use VPN instead

**Recovery Steps:**
1. Isolate affected NAS systems immediately by disconnecting from the network but do NOT power off (preserve volatile memory for forensics)
2. Report to cybercrime.gov.in and 1930 immediately, and consult legal counsel regarding DPDP Act breach notification requirements

**Official Guidance:** "Ensure timely implementation of security updates as per vendor advisories. Implement offline, air-gapped backups (physically disconnected) and use immutable backup solutions that cannot be encrypted or deleted." — I4C NAS Ransomware Advisory, March 2026

**Questions This Chunk Answers:**
- Why are ransomware groups targeting NAS devices at CA firms?
- How do attackers gain access to a company's Network Attached Storage?
- What is double extortion ransomware?
- Which ransomware groups target NAS devices in India?

**Embedding Priority:** HIGHEST  
**Tags:** ransomware, NAS, corporate-security, data-breach, double-extortion, I4C, CA-firms, QNAP, Synology

---

### KO-RANSOMWARE-002
**Chunk ID:** KO-RANSOMWARE-002  
**Parent Topic:** Network Security and Ransomware  
**Subtopic:** NAS Device Exploitation  
**Title:** Immutable Backups and Incident Response for NAS Ransomware  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** Ransomware Group targeting NAS-Advisory.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** March 2, 2026  
**Trust Score:** 10/10  

**Summary:** Effective NAS ransomware defense requires immutable backups, air-gapped storage, comprehensive logging, and a structured incident response plan.

**Detailed Context:** To combat the rising threat of ransomware targeting NAS devices, organizations must implement robust backup and monitoring strategies as outlined by I4C. Because modern ransomware strains are designed to traverse network shares and explicitly target attached backup repositories, relying solely on network-connected backups is insufficient. Organizations must implement offline, air-gapped backups — physical storage solutions disconnected from the primary network when not in use, making them unreachable by automated ransomware scripts. Furthermore, using immutable backup solutions (Write Once, Read Many format) ensures that even if an attacker gains administrative access, they cannot encrypt, alter, or delete existing backup archives. Monthly testing of restoration procedures is critical. Monitoring and detection form the second pillar of defense. NAS devices, firewalls, and authentication systems must have comprehensive logging enabled with automated alerts for suspicious activities: repeated failed logins, unusual access patterns during off-hours, and large outbound data transfers indicating pre-encryption exfiltration. In the event of a breach, organizations must follow a structured incident response plan prioritizing system isolation over immediate power loss, preserving critical forensic data for expert analysis. I4C specifically recommends engaging CERT-In empaneled incident response firms for forensics and data recovery.

**Keywords:** Immutable Backups, Air-gapped, Incident Response, WORM, Logging, Exfiltration Alerts, CERT-In, I4C

**Scam Type:** Ransomware Attack  
**Fraud Category:** Corporate Cybercrime  
**Attack Stage:** Encryption → Extortion → Recovery  
**Attack Vector:** Misconfigured backups, Lack of monitoring  
**Communication Channel:** Network shares, Remote management interfaces  
**Technology Used:** Immutable storage, SIEM, Firewalls  

**Psychological Triggers:**
- False sense of security from network-attached backups
- Panic-induced system reboots during an active attack

**Victim Profile:** Organizations with mature data generation but immature disaster recovery and backup isolation protocols.

**Detection Signals:**
- Alerts for mass file modifications or unusual file extensions appearing on network drives
- Logs showing anomalous administrative logins or changes to backup retention policies

**Red Flags:**
- Backups stored on the same network subnet or domain as the primary NAS
- No alerts configured for mass data deletion or bulk file encryption
- Backup restoration procedures have not been tested in recent months

**Prevention Steps:**
1. Implement completely offline, air-gapped backup solutions physically disconnected from the corporate network
2. Utilize immutable backup technologies (WORM) to ensure archived data cannot be encrypted or deleted
3. Schedule and execute monthly tests of all data restoration procedures to verify backup integrity
4. Enable comprehensive logging on all NAS interfaces, perimeter firewalls, and authentication systems
5. Configure real-time alerts for failed login thresholds, abnormal access times, and large-volume data transfers
6. Engage a CERT-In empaneled security firm for annual red team assessments of storage infrastructure

**Recovery Steps:**
1. Engage retained digital forensic experts and legal counsel immediately upon discovering unauthorized encryption
2. Contact I4C and national cybercrime reporting centers (1930) for assistance and intelligence sharing

**Official Guidance:** "Enable comprehensive logging on NAS, firewalls, and authentication systems. Configure alerts for failed logins, unusual access, and large data transfers." — I4C NAS Ransomware Advisory

**Questions This Chunk Answers:**
- What is an immutable backup and why is it needed for NAS devices?
- How should a company monitor its NAS for signs of a ransomware attack?
- What are the immediate incident response steps if a NAS is infected?
- How do I protect backups from ransomware?

**Embedding Priority:** HIGH  
**Tags:** incident-response, immutable-backups, air-gapped, network-security, CERT-In, I4C, mitigation

---

### KO-BROWSER-001
**Chunk ID:** KO-BROWSER-001  
**Parent Topic:** Malware and Credential Theft  
**Subtopic:** Browser Hijacking  
**Title:** Malicious Browser Extensions — Session Hijacking and Credential Theft  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** CybercriminalsusingmaliciousbrowserextensionstoperpetrateCybercrime.pdf  
**Source Authority:** I4C / NCRB  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9/10  

**Summary:** Cybercriminals distribute malicious browser extensions disguised as productivity tools to hijack user sessions, steal banking credentials, and manipulate web traffic for financial fraud.

**Detailed Context:** Malicious browser extensions have become a favored vector for cybercriminals. Unlike traditional executable malware, browser extensions operate directly within the user's web browser, granting inherent access to web traffic, keystrokes, session cookies, and rendered page content. These malicious add-ons often masquerade as legitimate tools — ad blockers, VPNs, productivity enhancers, or shopping assistants — to trick users into installing them. The attack mechanics rely on broad permission requests during installation. Users routinely accept prompts asking for the ability to read and change all your data on the websites you visit. Once granted, the malicious extension silently operates in the background performing keylogging to capture banking credentials, scraping session cookies to bypass Multi-Factor Authentication, and dynamically injecting malicious scripts into legitimate banking or cryptocurrency portals. Some advanced extensions facilitate Ad Fraud by altering search results or redirecting e-commerce traffic to affiliate links. In more severe cases, they act as a browser-in-the-browser backdoor, allowing remote threat actors to execute transactions directly from the victim's authenticated active sessions — traffic originates from the legitimate user's device and IP, bypassing anti-fraud systems. I4C specifically warns that cybercriminals have increasingly purchased legitimate abandoned extensions from their original developers and pushed malicious updates to existing user bases as a supply chain attack.

**Keywords:** Browser Extension, Add-on, Credential Theft, Session Hijacking, Keylogging, Ad Fraud, Malicious Scripts, Supply Chain, Chrome, Edge, I4C

**Scam Type:** Malware / Credential Harvesting  
**Fraud Category:** Session Hijacking and Identity Theft  
**Attack Stage:** Delivery → Installation → Silent Execution → Data Exfiltration  
**Attack Vector:** Web Stores (Chrome/Edge), Third-party websites  
**Communication Channel:** Web Browser Extensions  
**Technology Used:** JavaScript, Browser APIs, Chrome Web Store  

**Psychological Triggers:**
- Desire for convenience and productivity tools
- Greed via shopping discounts and coupons
- False trust in official browser web stores

**Victim Profile:** Everyday internet users, corporate employees seeking productivity hacks, and cryptocurrency investors.

**Detection Signals:**
- Browser running significantly slower or crashing frequently
- Unexpected redirects to unfamiliar search engines or advertising pages
- New unrecognized icons appearing in the browser extension toolbar

**Red Flags:**
- An extension requesting permissions that far exceed its stated function
- Extension developer has no recognizable website or contact information
- Sudden influx of intrusive pop-up ads on websites that do not normally display them

**Prevention Steps:**
1. Only install browser extensions from official marketplaces with verified developer reputations
2. Scrutinize all permission requests — reject extensions asking to read and change data on all websites unnecessarily
3. Limit the number of installed extensions to an absolute minimum
4. Use endpoint protection software that includes browser protection and malicious script blocking
5. Periodically audit installed extensions and remove any that are unrecognized, unused, or have changed ownership
6. Consider using a dedicated browser profile for banking that has zero extensions installed

**Recovery Steps:**
1. Immediately remove the suspicious extension and clear all browser cookies and cache
2. Force logout on all active sessions and reset passwords for critical accounts from a clean device

**Official Guidance:** "Always review the permissions an extension requests. If an extension demands excessive access to your browsing data beyond its core functionality, do not install it." — I4C Browser Extension Advisory

**Questions This Chunk Answers:**
- How do malicious browser extensions steal passwords?
- What should users look out for when installing a new browser add-on?
- How does a browser extension bypass MFA?
- Can a Chrome extension steal my bank password?

**Embedding Priority:** HIGH  
**Tags:** browser-extension, malware, credential-theft, session-hijacking, Chrome, Edge, I4C

---

### KO-BROWSER-002
**Chunk ID:** KO-BROWSER-002  
**Parent Topic:** Malware and Credential Theft  
**Subtopic:** Browser Hijacking  
**Title:** Enterprise Defense Against Malicious Browser Extensions  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** CybercriminalsusingmaliciousbrowserextensionstoperpetrateCybercrime.pdf  
**Source Authority:** I4C / NCRB  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9/10  

**Summary:** Securing environments against malicious extensions requires strict browser policies, routine permission audits, and enterprise-level allowlisting controls to prevent supply chain updates.

**Detailed Context:** Mitigating risks associated with malicious browser extensions requires a proactive approach from both individual users and enterprise IT administrators. Because cybercriminals often purchase legitimate abandoned extensions from their original developers and push malicious updates to the existing user base, a once-safe extension can become a severe threat overnight. This supply chain tactic bypasses initial user scrutiny, making continuous monitoring essential. For enterprises, the most effective defense is implementing strict browser management policies through Group Policy Objects (GPO) or Mobile Device Management (MDM). Administrators should enforce an allowlist approach, permitting only pre-approved business-critical extensions. Browser sync features must be carefully managed — a malicious extension installed on an unmanaged personal device can automatically synchronize and deploy onto a corporate device if the user is logged into the same browser profile. Individual users must rely on regular audits: Chrome and Edge provide built-in tools to restrict an extension's access to run only when clicked or only on specific sites rather than granting blanket access to all web traffic. Combining restrictive settings with robust endpoint anti-malware solutions that monitor for unauthorized DOM manipulation and malicious outbound connections significantly neutralizes the threat posed by rogue add-ons.

**Keywords:** GPO, Allowlist, Enterprise Security, Browser Management, Extension Sync, DOM Manipulation, Permission Audits, MDM, SIEM

**Scam Type:** Malware / Credential Harvesting  
**Fraud Category:** Corporate IT Security  
**Attack Stage:** Maintenance → Lateral Movement → Exfiltration  
**Attack Vector:** Extension Updates, Browser Sync  
**Communication Channel:** Browser update mechanisms  
**Technology Used:** Group Policy, MDM, Browser Sync APIs  

**Psychological Triggers:**
- Complacency with previously installed tools
- Habitual clicking of Update All without reviewing changelogs

**Victim Profile:** Enterprise networks where users have local administrative rights, and individuals who sync personal and work browser profiles.

**Detection Signals:**
- EDR alerts flagging unusual PowerShell or CMD execution originating from the browser process
- Network traffic analysis showing regular beacons to unknown overseas IP addresses

**Red Flags:**
- Extensions that were previously free suddenly displaying aggressive data-collection behavior
- Extensions that disappear from the official Web Store but remain installed locally
- Unexplained changes to the browser's default search engine or homepage settings

**Prevention Steps:**
1. Implement enterprise browser policies via GPO to enforce a strict allowlist of permitted extensions
2. Disable extension synchronization between personal and corporate browser profiles
3. Configure necessary extensions to only have access on-click or on explicitly required web domains
4. Keep the web browser and all security software updated to benefit from automated malicious extension blocklists
5. Educate employees on the dangers of shadow IT and untrusted productivity tools
6. Review extension change logs after every auto-update for unusual new permissions

**Recovery Steps:**
1. Use enterprise management tools to forcefully uninstall the identified malicious extension across all network endpoints simultaneously
2. Conduct a forensic review of the browser history and network logs to identify data that may have been accessed

**Official Guidance:** "Enterprise environments should default to blocking all third-party browser extensions, granting exceptions only after thorough security reviews." — I4C Browser Extension Advisory

**Questions This Chunk Answers:**
- How can companies stop employees from downloading dangerous browser extensions?
- Why did a safe extension suddenly become malicious?
- How do browser sync features pose a security risk?
- What is a browser extension supply chain attack?

**Embedding Priority:** HIGH  
**Tags:** enterprise-security, browser-policy, allowlist, GPO, MDM, mitigation, compliance

---

### KO-EAVESDROP-001
**Chunk ID:** KO-EAVESDROP-001  
**Parent Topic:** Network Security Threats  
**Subtopic:** Eavesdropping Attacks  
**Title:** Network Eavesdropping Attacks — Interception of Sensitive Financial Data  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercriminalsPerpetrating Eavesdropping attacktostealsensitivedata.pdf  
**Source Authority:** I4C / NCRB  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9/10  

**Summary:** Cybercriminals intercept network traffic on public Wi-Fi and unsecured connections using Man-in-the-Middle attacks to steal banking credentials, OTPs, and sensitive personal data.

**Detailed Context:** Network eavesdropping attacks occur when cybercriminals intercept, monitor, and potentially alter network communications between users and legitimate services. These attacks are most prevalent on unsecured public Wi-Fi networks in cafes, airports, hotels, and co-working spaces where traffic is not adequately encrypted. The primary method is the Man-in-the-Middle (MitM) attack, where the attacker positions themselves between the victim's device and the legitimate network gateway. Using tools like Wireshark, Ettercap, or custom rogue access points, the attacker intercepts all transmitted data packets. When the victim connects to an impersonated Wi-Fi network — set up with the same SSID as the legitimate network — all their traffic flows through the attacker's device. For HTTP connections (non-HTTPS), all data including login credentials, session cookies, and OTPs is transmitted in plaintext and can be captured directly. For HTTPS connections, attackers may attempt SSL stripping to downgrade the connection to HTTP. Beyond public Wi-Fi, eavesdropping occurs at the ISP level through BGP hijacking for state-sponsored attacks, or within corporate networks through ARP poisoning and rogue DHCP servers deployed by insiders. The I4C advisory emphasizes that financial transactions conducted over unencrypted connections at public hotspots are particularly vulnerable to real-time credential interception.

**Keywords:** Eavesdropping, Man-in-the-Middle, MitM, public Wi-Fi, SSL stripping, ARP poisoning, rogue access point, Wireshark, packet capture, network interception

**Scam Type:** Network Interception  
**Fraud Category:** Credential Theft / Data Theft  
**Attack Stage:** Network Setup → Traffic Interception → Credential Capture → Account Takeover  
**Attack Vector:** Rogue Wi-Fi, ARP Poisoning  
**Communication Channel:** Public Wi-Fi, Unsecured Networks  
**Technology Used:** Wireshark, Ettercap, Rogue Access Points, SSL Stripping  

**Psychological Triggers:**
- Convenience of using free public Wi-Fi
- False sense of security from HTTPS padlock icon
- Urgency of completing financial transactions on the go

**Victim Profile:** Business travelers, remote workers, and individuals using public Wi-Fi for banking or financial transactions.

**Detection Signals:**
- Unexpected SSL certificate warnings or browser security alerts when accessing familiar websites
- Significantly slower network speeds than expected on public Wi-Fi

**Red Flags:**
- Multiple Wi-Fi networks with identical names at a venue (legitimate vs rogue access point)
- Browser showing NOT SECURE warning for a normally HTTPS website
- Being asked to accept a new security certificate for a familiar banking website

**Prevention Steps:**
1. Avoid conducting banking transactions or entering sensitive credentials on public Wi-Fi networks
2. Use a reputable VPN service on public networks to encrypt all traffic end-to-end
3. Ensure websites display HTTPS (padlock icon) before entering any credentials — never accept security certificate warnings
4. Enable HTTPS-only mode in your browser settings to prevent SSL stripping attacks
5. Use mobile data (cellular) rather than public Wi-Fi for banking and financial activities
6. Enable two-factor authentication so that even intercepted credentials cannot be used alone

**Recovery Steps:**
1. Change passwords for all accounts accessed on the compromised network from a secure connection
2. Contact your bank immediately if you conducted financial transactions on public Wi-Fi and notice unauthorized activity

**Official Guidance:** "Avoid using public Wi-Fi for financial transactions; use a VPN and ensure HTTPS is active before entering any sensitive information." — I4C Eavesdropping Advisory

**Questions This Chunk Answers:**
- Can someone steal my bank password on public Wi-Fi?
- What is a Man-in-the-Middle attack?
- Is it safe to do internet banking on a coffee shop Wi-Fi?
- What is SSL stripping?

**Embedding Priority:** HIGH  
**Tags:** eavesdropping, MitM, public-Wi-Fi, SSL-stripping, network-security, VPN, I4C

---

### KO-VCMALWARE-001
**Chunk ID:** KO-VCMALWARE-001  
**Parent Topic:** Malware Attacks  
**Subtopic:** Video Conference Malware  
**Title:** Malicious Executables Distributed During Video Conferences  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** MaliciousExecutableFilesdistributedduringVideoConferences(VCs).pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Cybercriminals exploit the trust of video conference meetings to distribute malicious executable files, RATs, and spyware under the guise of presentation materials or meeting utilities.

**Detailed Context:** The explosive growth of remote work and virtual meetings has created a new attack vector that I4C has explicitly warned about: malware distribution during video conferences. Cybercriminals infiltrate legitimate meetings or set up fraudulent meeting invitations where they exploit the file-sharing features of platforms like Zoom, Microsoft Teams, Cisco Webex, and Google Meet to distribute malicious executable files. The attack scenario typically involves an attacker joining a meeting as a participant, waiting for an opportune moment, and then using the in-meeting chat or screen sharing feature to send a file disguised as a presentation, utility, or meeting supplement. File names are carefully crafted to appear legitimate: Meeting_Notes_Q4.exe, Presentation_Viewer.exe, TeamAccess_Tool.msi. Victims who open these files typically receive no warning beyond a standard OS execution prompt. Upon execution, the malware installs Remote Access Trojans (RATs) such as njRAT, AsyncRAT, or Quasar RAT, giving the attacker complete persistent access to the victim's device. This access is used to exfiltrate sensitive corporate files, deploy banking trojans, activate the webcam and microphone for corporate espionage, or install ransomware. A more sophisticated variant involves attackers creating a fake urgent meeting with a malicious download link for a fake meeting plugin required to join. The I4C advisory specifically flags incidents where Indian government and corporate meeting participants have been targeted by APT groups distributing malicious PowerPoint files with embedded macros.

**Keywords:** Video conference malware, Zoom, Teams, RAT, njRAT, AsyncRAT, fake meeting, malicious executable, corporate espionage, macro attack, I4C

**Scam Type:** Malware Distribution  
**Fraud Category:** Corporate Espionage / Data Theft  
**Attack Stage:** Meeting Infiltration → Malicious File Sharing → RAT Installation → Exfiltration  
**Attack Vector:** Video Conference Chat, Email Meeting Links  
**Communication Channel:** Zoom, Teams, Webex, Google Meet  
**Technology Used:** RAT, Malicious Office Macros, Fake Meeting Plugins  

**Psychological Triggers:**
- Trust in colleagues and meeting context
- Urgency to stay productive during meetings
- Authority — files shared by a presenter are assumed legitimate

**Victim Profile:** Remote workers, corporate employees attending virtual meetings, and government officials using video conferencing platforms.

**Detection Signals:**
- Unexpected file sharing during a meeting from an unfamiliar participant
- Antivirus alerts triggered immediately after opening a meeting-shared file

**Red Flags:**
- A meeting participant sharing an .exe, .bat, .msi, or .ps1 file in the meeting chat
- A meeting invitation with a download link for a plugin not recognizable from the platform's official website
- Office files from meetings enabling macros on a prompt

**Prevention Steps:**
1. Never open executable files (.exe, .bat, .msi) shared during video conferences without prior verification
2. Disable macros by default in Microsoft Office and do not enable macros from meeting-shared documents
3. Use only official meeting platform plugins downloaded from the vendor's official website
4. Enable endpoint protection software capable of scanning files before opening
5. Report suspicious file sharing to your IT department immediately during the meeting
6. Verify the identity of all participants at the start of sensitive meetings using unique meeting passwords or waiting rooms

**Recovery Steps:**
1. Disconnect the infected device from the network immediately and contact IT security
2. Report to 1930 and cybercrime.gov.in if sensitive data was compromised

**Official Guidance:** "Never execute files received during video conferences without verification; malicious executables shared during meetings can result in complete device compromise and data theft." — I4C Video Conference Malware Advisory

**Questions This Chunk Answers:**
- Can I get a virus from a Zoom meeting?
- How do hackers share malware during Microsoft Teams calls?
- What should I do if someone sends me an .exe file in a video call?
- What is a Remote Access Trojan (RAT)?

**Embedding Priority:** HIGH  
**Tags:** video-conference, RAT, malware, Zoom, Teams, corporate-security, I4C, macro-attack

---

### KO-ARMYIMPERS-001
**Chunk ID:** KO-ARMYIMPERS-001  
**Parent Topic:** Social Engineering Fraud  
**Subtopic:** Military Impersonation  
**Title:** Army Personnel Impersonation for Financial and Matrimonial Fraud  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** FraudstersusingArmypersonneldetailstoperpetratefinancialcyberfrauds.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Fraudsters steal identities of Indian Army personnel including photos and service details to impersonate them on matrimonial sites and social media for romance fraud and advance fee scams.

**Detailed Context:** I4C has identified a widespread pattern where fraudsters misuse the identities of Indian Army and paramilitary personnel to conduct financial and matrimonial cyber fraud. The fraudsters obtain photographs and personal details of serving army officers and jawans from social media profiles, military discussion forums, regimental websites, or leaked data. They create convincing fake profiles on matrimonial platforms (Jeevansaathi, Shaadi.com), social media (Facebook, Instagram), and WhatsApp groups, presenting themselves as honorable, well-earning army personnel. The authority, respectability, and perceived financial stability of army personnel make these fake profiles extremely effective in building trust with targets — particularly women on matrimonial platforms and their families. Once trust is established over weeks or months of communication, the fraudster introduces financial needs: they are posted at an inaccessible location (Siachen, border areas, ship), cannot access banking due to operational security, have a valuable item (foreign currency, gold, laptop, phone) to send to the victim but need customs clearance money, or require emergency funds for medical treatment. These narratives exploit the recipient's empathy for military service. Victims transfer money via UPI, bank transfer, or Western Union, after which the fraudster disappears. I4C notes that organized gangs in Jharkhand (Jamtara region), West Bengal, and certain Mewat clusters are particularly active in this fraud vector.

**Keywords:** Army impersonation, military fraud, matrimonial fraud, fake soldier profile, advance fee, customs fraud, Jharkhand fraud gang, I4C

**Scam Type:** Impersonation / Romance Scam  
**Fraud Category:** Advance Fee Fraud / Identity Theft  
**Attack Stage:** Profile Creation → Trust Building → Financial Extraction  
**Attack Vector:** Matrimonial Sites, Social Media  
**Communication Channel:** WhatsApp, Facebook, Matrimonial Sites  
**Technology Used:** Fake profiles, Stolen military photos  

**Psychological Triggers:**
- Respect and trust in military personnel
- Emotional investment in romantic relationship
- Empathy for hardships of military service
- Desire for a secure, well-settled partner

**Victim Profile:** Women on matrimonial platforms, families seeking army or paramilitary grooms, and anyone befriending army personnel online.

**Detection Signals:**
- Profile pictures show an individual always in uniform with no personal/casual photos
- The person claims to be in a location with no internet but is still messaging actively

**Red Flags:**
- Claiming to need money for customs clearance for a valuable package being sent as a gift
- Requesting money urgently while claiming operational deployment prevents banking access
- Unable to video call due to security protocols but actively chatting on WhatsApp

**Prevention Steps:**
1. Verify the identity of any person claiming to be an army officer using the Indian Army's official verification mechanisms
2. Never transfer money to someone you have not met in person regardless of their claimed profession
3. Report suspicious profiles claiming to be army personnel to the nearest Army cyber cell or cybercrime.gov.in
4. Contact the regiment or unit the person claims to belong to for independent verification
5. Be wary of any request for money to release a package, clear customs, or provide emergency medical funds

**Recovery Steps:**
1. Stop all communication immediately and do not transfer any additional funds
2. Report to cybercrime.gov.in and the nearest police station with all chat screenshots and transaction records

**Official Guidance:** "Verify the identity of persons claiming to be army personnel before establishing any financial relationship; the Indian Army does not require personnel to solicit funds from civilians." — I4C Military Impersonation Advisory

**Questions This Chunk Answers:**
- How do fraudsters impersonate army personnel online?
- Why should I be suspicious if an army officer asks me for money?
- How do I verify if someone is really in the Indian Army?
- What is military romance fraud?

**Embedding Priority:** HIGH  
**Tags:** army-impersonation, military-fraud, romance-scam, matrimonial-fraud, advance-fee, I4C

---

### KO-CPANEL-001
**Chunk ID:** KO-CPANEL-001  
**Parent Topic:** Web Infrastructure Security  
**Subtopic:** Server and Control Panel Attacks  
**Title:** cPanel and WHM Exploitation for Website Hijacking and Malware Distribution  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** cPanel  WHM -advisory.pdf  
**Source Authority:** I4C / CERT-In  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9.5/10  

**Summary:** Cybercriminals exploit unpatched cPanel and WHM vulnerabilities to hijack web hosting accounts, redirect websites to malicious content, and use compromised servers as attack infrastructure.

**Detailed Context:** cPanel and WHM (Web Host Manager) are widely used web hosting control panels that manage millions of websites globally, including numerous Indian business and e-commerce sites. I4C and CERT-In warn that cybercriminals actively target these systems due to their administrative power: a compromised cPanel account grants full control over an entire website including databases, email accounts, file systems, and subdomains. Attack vectors include exploitation of unpatched cPanel vulnerabilities (CVEs in cPanel's API, Exim mail server component, or AutoSSL), brute-forcing weak cPanel passwords, credential stuffing using credentials from third-party data breaches, and phishing attacks targeting hosting account holders. Once inside a cPanel account, attackers typically: inject malicious code into website files (PHP backdoors, webshells) for persistent access and malware distribution to site visitors; redirect legitimate website traffic to phishing or malware-serving pages; use the compromised server as a spam relay sending thousands of phishing emails using the domain's reputation; set up hidden subdomains for hosting illegal content; or install cryptomining scripts that abuse the server's computational resources. For WHM (which manages multiple cPanel accounts on a server), a single WHM compromise can result in the mass compromise of every hosted website on that server. The advisory specifically warns about the Exim mail server vulnerability that allows remote code execution without authentication on unpatched cPanel versions.

**Keywords:** cPanel, WHM, web hosting, PHP backdoor, webshell, Exim vulnerability, server hijacking, spam relay, cryptomining, CERT-In, I4C

**Scam Type:** Infrastructure Attack  
**Fraud Category:** Web Hijacking / Server Exploitation  
**Attack Stage:** Reconnaissance → Exploitation → Backdoor Installation → Abuse  
**Attack Vector:** Unpatched Vulnerabilities, Credential Stuffing, Phishing  
**Communication Channel:** Web hosting control panels, Admin portals  
**Technology Used:** cPanel, WHM, Exim, PHP Webshells  

**Psychological Triggers:**
- Website owners assuming shared hosting providers handle all security
- Difficulty monitoring backend server activity

**Victim Profile:** Small and medium business owners using shared or VPS hosting, web agencies managing multiple client sites, and individual website owners.

**Detection Signals:**
- Unexplained new files in website directories or modified timestamps on existing files
- Sudden increase in outbound email traffic or spam complaints from your domain

**Red Flags:**
- cPanel shows login activity from unrecognized IP addresses
- Website visitors report being redirected to unknown sites
- Hosting provider warns of abuse (spam relay, DDoS participation)

**Prevention Steps:**
1. Keep cPanel and WHM updated to the latest version immediately — apply security patches within 24 hours of release
2. Use strong unique passwords for cPanel and enable two-factor authentication (2FA)
3. Restrict cPanel access by IP address using the Host Access Control feature
4. Regularly audit FTP and cPanel access logs for unauthorized login attempts
5. Enable ModSecurity WAF in cPanel to block common web application attacks
6. Monitor file system for unauthorized changes using cPanel's File Manager or a file integrity monitoring tool

**Recovery Steps:**
1. Reset all cPanel credentials and revoke all active sessions immediately
2. Scan all website files for backdoors using a tool like Imunify360 or Maldet, restore clean files from backup, and report to CERT-In and cybercrime.gov.in

**Official Guidance:** "Immediately update cPanel/WHM to the latest version and enable 2FA on all hosting control panel accounts to prevent unauthorized access." — CERT-In / I4C cPanel Advisory

**Questions This Chunk Answers:**
- How do hackers get into a cPanel account?
- Why is my website redirecting to a different site?
- What can a hacker do with access to cPanel?
- How do I secure my cPanel hosting account?

**Embedding Priority:** HIGH  
**Tags:** cPanel, WHM, web-hosting, server-security, PHP-backdoor, CERT-In, I4C, Exim-vulnerability

---

### KO-IPHISHNG-001
**Chunk ID:** KO-IPHISHNG-001  
**Parent Topic:** Mobile Device Fraud  
**Subtopic:** Stolen iPhone Credential Theft  
**Title:** Fake Apple Support SMS Phishing to Bypass Activation Lock on Stolen iPhones  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** Apple iPhone Phishing Link Advisory.pdf  
**Source Authority:** NCTAU / I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** May 5, 2026  
**Trust Score:** 10/10  

**Summary:** Fraudsters target victims of stolen iPhones by sending fraudulent SMS impersonating Apple Support to steal Apple ID credentials and bypass Activation Lock, enabling device resale.

**Detailed Context:** NCTAU uncovered a sophisticated phishing operation targeting users who have recently lost their Apple iPhones. Perpetrators who possess stolen devices exploit victims' desperation to locate their phones. They send fraudulent SMS messages closely mimicking Find My iPhone or Apple Support notifications, often from numeric SMS headers claiming the lost device has been temporarily switched on or requires urgent action to erase sensitive data. When the victim clicks the phishing link in the SMS, they are redirected to a deceptive counterfeit website mirroring the official Apple Support or iCloud login portal using deceptive domain names (e.g., ud.com-in.support). The victim is prompted to enter their Apple ID credentials followed by the 2FA code sent by Apple. Once attackers harvest these credentials and OTPs, they immediately take over the victim's iCloud account, remove the linked Apple ID from the stolen device, which disables the Find My iPhone feature and bypasses Apple's Activation Lock. This allows thieves to freely resell or reuse the stolen iPhone without any restrictions — the device goes from worthless (locked) to fully functional and marketable. NCTAU notes this scheme is frequently executed by theft-to-phishing organized gangs who snatch phones in public and then immediately initiate the phishing SMS campaign while the victim is still panicking.

**Keywords:** iPhone, iCloud, Find My iPhone, Apple Support, phishing, SMS spoofing, Activation Lock, device theft, NCTAU, 2FA bypass, May 2026

**Scam Type:** Phishing  
**Fraud Category:** Device Theft and Account Takeover  
**Attack Stage:** Physical Theft → Social Engineering → Credential Theft → Account Takeover → Device Unlock  
**Attack Vector:** SMS Phishing  
**Communication Channel:** SMS  
**Technology Used:** Phishing websites, SMS spoofing, Apple iCloud  

**Psychological Triggers:**
- Urgency of recovering a just-stolen device
- Hope that the device has been found
- Fear of personal data falling into wrong hands

**Victim Profile:** Individuals who have recently had their Apple iPhones stolen or lost.

**Detection Signals:**
- SMS messages about a lost iPhone coming from unknown numeric headers or international numbers
- URLs that look similar to iCloud but have slight misspellings or suspicious TLDs

**Red Flags:**
- Unsolicited messages claiming a lost device has been found immediately after theft
- Urgent requests to enter credentials to track a lost phone
- Being asked to enter an OTP on a non-apple.com domain

**Prevention Steps:**
1. Avoid clicking links in SMS about lost devices — manually visit https://www.icloud.com/find directly
2. Carefully verify the URL before entering any Apple ID credentials
3. Request blocking of the lost mobile at the official CEIR Portal (ceir.gov.in)
4. Never disclose OTPs to anyone or enter them on unverified websites
5. Only use the official Apple Find Devices service at https://www.icloud.com/find
6. Set up a Recovery Key for your Apple ID at id.apple.com to maintain account access independently

**Recovery Steps:**
1. Report the phishing attempt to cybercrime.gov.in or call 1930 immediately
2. Change Apple ID passwords immediately via id.apple.com from a different device if credentials were entered

**Official Guidance:** "Your awareness and caution are the strongest defense against phishing attacks. Always activate Two-Factor Authentication (2FA), use strong passwords, and keep devices updated." — NCTAU, May 5, 2026

**Questions This Chunk Answers:**
- How do thieves unlock a stolen iPhone using phishing?
- What happens if I click a Find My iPhone text message after losing my phone?
- Why am I getting texts from Apple Support about my stolen phone?
- How do I block my stolen iPhone in India?

**Embedding Priority:** HIGHEST  
**Tags:** iPhone, phishing, stolen-device, Apple, iCloud, Activation-Lock, NCTAU, SMS-phishing

---

### KO-IPHISHNG-002
**Chunk ID:** KO-IPHISHNG-002  
**Parent Topic:** Mobile Device Fraud  
**Subtopic:** Stolen iPhone Credential Theft  
**Title:** Technical Mechanics of iCloud 2FA Bypass for Device Monetization  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** Apple iPhone Phishing Link Advisory.pdf  
**Source Authority:** NCTAU / I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** May 5, 2026  
**Trust Score:** 10/10  

**Summary:** The technical execution of iPhone phishing involves real-time 2FA relay through fake portals to capture Apple IDs and bypass two-factor authentication, enabling full device monetization.

**Detailed Context:** The mechanics behind the iPhone phishing scam rely on creating convincing fake infrastructure. Attackers register deceptive domains such as ud.com-in.support, designed to mimic the Apple sign-in page UI exactly. When a victim is lured to this site via phishing SMS, they see a login screen asking for their Apple ID and password. The attack does not stop at simple credential harvesting. Because Apple accounts are protected by 2FA, the fake website is programmed to prompt the user for the 6-digit verification code. As the victim attempts to log into the fake site, the attackers simultaneously try to log into the real iCloud portal — this triggers Apple to send a real 2FA code to the victim's trusted devices or phone number. Unsuspecting victims enter this real 2FA code into the fake website, handing it directly to the attackers in real-time. This is an Adversary-in-the-Middle (AiTM) relay attack. With full access to the account, perpetrators execute the final phase: they navigate to iCloud's Find Devices section and remove the stolen iPhone from the account. This critical step disables Find My iPhone and removes the Activation Lock. The previously bricked hardware becomes unlocked and clean, ready to be sold on the secondary market. NCTAU states this scheme has become highly industrialized with specialized roles in the criminal syndicate — thieves, phishing site operators, iCloud unlockers, and device resellers all operating as distinct functions.

**Keywords:** Apple ID, 2FA bypass, AiTM, Adversary-in-the-Middle, fake portal, device monetization, Activation Lock bypass, iCloud, NCTAU

**Scam Type:** Phishing  
**Fraud Category:** Device Theft and Account Takeover  
**Attack Stage:** Credential Harvesting → 2FA Relay → Account Takeover → Device Unlocking → Resale  
**Attack Vector:** Fake Websites, AiTM Proxy  
**Communication Channel:** SMS, Web Browser  
**Technology Used:** Phishing domains, Real-time 2FA relay, AiTM proxy  

**Psychological Triggers:**
- Trust in familiar Apple brand imagery and UI
- Panic regarding stolen personal property driving hasty action

**Victim Profile:** Victims of recent iPhone theft who are eager to recover their device or secure their data.

**Detection Signals:**
- URL in the browser does not exactly match apple.com or icloud.com
- Site prompts for 2FA code immediately after password without any loading delay

**Red Flags:**
- SMS links pointing to domains like icloud-secure.info or ud.com-in.support
- Receiving a 2FA code from Apple when you haven't initiated a login on an official Apple application
- Being instructed to remove device from account to track it

**Prevention Steps:**
1. Always activate Two-Factor Authentication and use strong passwords
2. Keep devices updated with the latest security patches
3. Manually type https://www.icloud.com/find into browser rather than clicking links
4. Request blocking of lost/stolen mobile at the CEIR Portal at ceir.gov.in
5. Never enter OTPs on websites accessed via SMS links

**Recovery Steps:**
1. Immediately contact Apple Support to reclaim the account if compromised
2. Report the incident to cybercrime.gov.in and file a police report for the stolen device

**Official Guidance:** "Do not remove devices from your Apple ID without verification and ensure Find My iPhone remains active at all times." — NCTAU, May 5, 2026

**Questions This Chunk Answers:**
- How do scammers bypass Apple's Two-Factor Authentication?
- What do fake iCloud login pages look like?
- Why do thieves want me to remove my stolen iPhone from my Apple ID?
- What is an Adversary-in-the-Middle attack?

**Embedding Priority:** HIGH  
**Tags:** 2FA-bypass, AiTM, Apple-ID, phishing, Activation-Lock, iCloud, NCTAU

---

### KO-BLACKHATSEO-001
**Chunk ID:** KO-BLACKHATSEO-001  
**Parent Topic:** Web Infrastructure Exploitation  
**Subtopic:** Black Hat SEO and Website Compromise  
**Title:** Content Injection via Black Hat SEO on Reputed Indian Websites  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** Advisory-on-Black-Hat-SEO-based-unlawful.pdf  
**Source Authority:** NCTAU / I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** December 22, 2025  
**Trust Score:** 10/10  

**Summary:** Cybercriminals exploit vulnerabilities in reputed Indian websites to inject illegal betting, gambling, and adult content links, using Black Hat SEO to redirect traffic and boost scam site rankings.

**Detailed Context:** NCTAU identified a widespread global trend targeting Indian websites through Black Hat Search Engine Optimization (SEO). Malicious actors perform reconnaissance to identify highly ranked reputed websites as amplification targets for harmful content. The core modus operandi involves exploiting unpatched plugins or outdated server vulnerabilities. Once the attackers compromise the infrastructure, they implant malicious pages directly onto the server and insert redirects that route legitimate visitors to offshore betting, gambling, and adult content platforms. The attackers embed spam keywords — rummy, betting, crypto, pikachu app — into compromised sites, dramatically boosting the search engine ranking of scam websites through high-authority malicious backlinks. The redirections are designed to trigger primarily on mobile devices, making them harder for web administrators checking via desktop to detect. This unlawful promotion exposes innocent users to severe financial fraud through illegal gambling, and the infrastructure is frequently linked to the illicit renting of WhatsApp accounts for conducting fraud. Compromised .gov.in and educational .ac.in domains are particularly damaging as they carry inherent credibility that massively inflates the target scam website's search authority. NCTAU notes that Chinese-language cybercrime syndicates operating in Southeast Asia are among the primary actors behind this campaign targeting India.

**Keywords:** Black Hat SEO, content injection, illegal betting, SEO poisoning, malicious backlinks, website compromise, unpatched plugins, mobile redirection, NCTAU, December 2025

**Scam Type:** Infrastructure Compromise  
**Fraud Category:** Cyberattack / Illegal Gambling Promotion  
**Attack Stage:** Reconnaissance → Exploitation → Content Injection → Traffic Diversion  
**Attack Vector:** Unpatched CMS plugins, outdated web frameworks  
**Communication Channel:** Search Engines, Compromised Websites  
**Technology Used:** Malicious redirects, Mobile-targeted scripts, .htaccess injection  

**Psychological Triggers:**
- Trust in legitimate search engine results
- Curiosity when seeing unexpected search snippets for official sites

**Victim Profile:** General internet users searching for legitimate information, and website administrators who fail to patch their CMS systems.

**Detection Signals:**
- Search engine results for official sites displaying betting or crypto keywords
- Mobile device clicks redirect to a completely different unrelated website

**Red Flags:**
- Unexpected spikes in traffic to specific unusual pages on a server
- Presence of unfamiliar files in web directories
- Official websites displaying spam keywords in meta descriptions on Google

**Prevention Steps:**
1. Keep CMS platforms, plugins, themes, and server software current and updated
2. Immediately update web servers using Microsoft .NET frameworks and Apache/Nginx versions
3. Conduct routine malware and code injection scans targeting suspicious file types
4. Deploy a Web Application Firewall (WAF) to block SQL injection and XSS
5. Monitor access logs continuously for anomalies, unauthorized logins, or sudden traffic spikes
6. Limit write access to essential directories and disable unnecessary file uploads

**Recovery Steps:**
1. Remove injected malicious content and restore from clean backups
2. Report incidents to CERT-In at incident@cert-in.org.in and cybercrime.gov.in

**Official Guidance:** "Unauthorized access, content injection, or assisting such activities is punishable under Sections 43 and 66 of the IT Act, 2000." — NCTAU, December 22, 2025

**Questions This Chunk Answers:**
- How do hackers redirect government websites to betting apps?
- What is Black Hat SEO and how is it used for cybercrime?
- Why does a legitimate website show gambling ads on mobile but not on desktop?
- How do I check if my website has been hacked and injected with spam links?

**Embedding Priority:** HIGHEST  
**Tags:** Black-Hat-SEO, website-hacking, betting-scams, content-injection, NCTAU, CERT-In

---

### KO-BLACKHATSEO-002
**Chunk ID:** KO-BLACKHATSEO-002  
**Parent Topic:** Web Infrastructure Exploitation  
**Subtopic:** Black Hat SEO and Website Compromise  
**Title:** LinkedIn Recruitment of Tech Professionals for Black Hat SEO Operations  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** Advisory-on-Black-Hat-SEO-based-unlawful.pdf  
**Source Authority:** NCTAU / I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** December 22, 2025  
**Trust Score:** 10/10  

**Summary:** Cybercriminal syndicates actively recruit ethical hackers and developers on LinkedIn with high-salary offers (₹3L/month) to conduct illegal Black Hat SEO, malware development, and backlink injection.

**Detailed Context:** An alarming recruitment tactic has emerged where cybercriminal syndicates leverage LinkedIn to hire skilled technology professionals. The criminals seek out ethical hackers, penetration testers, and developers to facilitate illegal activities including Black Hat SEO, SEO poisoning, malware development, and infrastructure exploitation. Recruiters target highly visible professionals by sending direct messages containing lucrative high-salary lures — individuals have been offered salaries of up to ₹3,00,000 per month specifically for roles related to SEO poisoning and injecting backlinks into vulnerable websites. Recruiters attempt to normalize the behavior, falsely claiming that no site is harmed or disrupted during the process and that the work is focused on identifying vulnerable sites to inject links for outbound traffic to casino, betting, and escort sites. The requested tasks involve injecting links into homepages or inner pages of high-authority domains (.edu, .gov, .org). NCTAU emphasizes this illicit recruitment is a critical supply chain component for global scam operations, providing the technical talent needed to compromise reputed infrastructure. Individuals who accept such roles can face prosecution under Sections 43 and 66 of the IT Act 2000, and potentially under organized crime provisions, even if they did not directly perpetrate theft.

**Keywords:** LinkedIn recruitment, ethical hackers, SEO poisoning, malware development, high-salary lures, illicit activities, ₹3L salary, NCTAU, IT Act 2000

**Scam Type:** Illicit Recruitment  
**Fraud Category:** Cybercrime Facilitation  
**Attack Stage:** Recruitment → Operations  
**Attack Vector:** Social Media (LinkedIn)  
**Communication Channel:** LinkedIn Direct Messages  
**Technology Used:** LinkedIn, WhatsApp messaging  

**Psychological Triggers:**
- Greed via exorbitant salary offers for simple-seeming tasks
- Flattery for specific technical skills
- Rationalization that the activity is harmless

**Victim Profile:** Ethical hackers, penetration testers, SEO specialists, and web developers job-seeking on professional networks.

**Detection Signals:**
- Unsolicited LinkedIn job offers offering extremely high salaries for SEO or penetration testing tasks
- Job descriptions explicitly mentioning injecting backlinks into .gov or .edu domains

**Red Flags:**
- Recruiters asking candidates to perform tasks on third-party websites as part of the interview
- Job roles focused on promoting casinos, betting, or adult content through unauthorized means
- Promises of ₹3L+/month for part-time SEO work with no verifiable company identity

**Prevention Steps:**
1. Carefully verify the identity and company of any recruiter reaching out on professional networks
2. Refuse any interview tasks involving injecting code or links into third-party websites without authorization
3. Apply security headers (CSP, X-Frame-Options, HSTS) to your own infrastructure
4. Audit your backlink profile regularly with tools like SEMrush or Ahrefs to detect unauthorized backlinks
5. Report suspicious recruitment attempts to cybercrime.gov.in and CERT-In

**Recovery Steps:**
1. Report malicious recruiter profiles to LinkedIn and cybercrime.gov.in
2. Block and report all contact details provided by the suspected criminal recruiter

**Official Guidance:** "Participating in illegal Black Hat SEO activities, even as a paid contractor, is punishable under the IT Act 2000. Report such recruitment to cybercrime.gov.in." — NCTAU, December 22, 2025

**Questions This Chunk Answers:**
- Are cybercriminals recruiting tech workers on LinkedIn?
- What does a Black Hat SEO recruitment message look like?
- Is it illegal to inject backlinks into vulnerable websites for money?
- What happens if I get caught doing illegal SEO work?

**Embedding Priority:** HIGH  
**Tags:** LinkedIn-recruitment, cybercrime-jobs, SEO-poisoning, NCTAU, IT-Act, ethical-hackers

---

### KO-BANKTROJAN-001
**Chunk ID:** KO-BANKTROJAN-001  
**Parent Topic:** Malware Attacks  
**Subtopic:** Banking Trojans  
**Title:** Banking Trojans Disguised as Legitimate Applications — Infection and Evasion  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** BankingTrojans(Malware)stealingconfidentialinformationtodefraudcitizens.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** April 21, 2022  
**Trust Score:** 10/10  

**Summary:** Banking Trojans like Sharkbot and Escobar steal banking credentials by disguising themselves as legitimate apps, deploying screen overlays, and intercepting OTPs while actively evading antivirus detection.

**Detailed Context:** A banking Trojan is a highly specialized piece of malware designed to steal banking credentials from internet and mobile banking users. I4C documented a surge in advanced Trojans including Sharkbot, Escobar, Zbot, and Trickbot targeting Indian citizens. These trojans are predominantly distributed by masking them as legitimate applications — mobile banking apps, payment apps, tax filing utilities — which users download from official or third-party stores. Infection vectors also include email attachments, malicious links, drive-by downloads from malicious websites, and deceptive pop-up windows claiming the device needs a security update. These Trojans actively avoid antivirus detection using sophisticated evasion techniques: maintaining dormant capabilities (activating only when specific banking apps are opened), hiding malicious components within other benign files, integrating as part of a rootkit that modifies core OS functions, or utilizing heavy code obfuscation that changes the malware's signature with each infection. Once installed, the banking malware creates a backdoor granting fraudsters remote access. The primary modus operandi involves a configuration file downloaded from a malicious C2 (Command and Control) server that specifies which banking domains to monitor. As soon as the victim attempts to access online banking, the malware detects the attempt and alerts the hacker-controlled server — initiating the overlay attack in real-time.

**Keywords:** Banking Trojan, Malware, Sharkbot, Escobar, Zbot, Trickbot, backdoor, rootkit, obfuscation, C2 Server, evasion, I4C, April 2022

**Scam Type:** Malware Injection  
**Fraud Category:** Financial Fraud / Credential Theft  
**Attack Stage:** Infection → C2 Communication → Monitoring → Overlay Attack → Data Exfiltration  
**Attack Vector:** Malicious Apps, Email Attachments, Drive-by Downloads  
**Communication Channel:** Fake Apps, Malicious Emails  
**Technology Used:** Android APKs, Trojans, Rootkits, C2 Servers  

**Psychological Triggers:**
- Trust in downloading apps from what appear to be official sources
- Urgency via fake security update pop-ups

**Victim Profile:** Individuals who use mobile banking or internet banking and download applications from unverified sources.

**Detection Signals:**
- Device performance issues or unexpected battery drain indicating background malware activity
- Unusual permissions requested by seemingly simple applications

**Red Flags:**
- Downloading an app that immediately hides its icon from the app drawer
- Emails from unknown senders containing unexpected zip files or documents
- Pop-up windows urging installation of a security update for your banking app

**Prevention Steps:**
1. Avoid downloading software from unofficial sources — use only official app stores
2. Remove non-essential applications from your devices to minimize attack surface
3. Ensure operating systems and applications are updated to current versions
4. Do not open emails or attachments from unknown individuals
5. Deploy traffic filtering solutions that can spot suspicious network activity
6. Enable banking app notifications for all transactions and review them regularly

**Recovery Steps:**
1. Factory reset the infected device to clear rootkits and hidden malware
2. Immediately change all banking passwords from a separate clean device

**Official Guidance:** "Update anti-malware and anti-virus software and conduct regular network scans." — I4C Banking Trojan Advisory, April 2022

**Questions This Chunk Answers:**
- What is a banking trojan and how does it get on my phone?
- Why didn't my antivirus detect the Sharkbot malware?
- How do fake banking apps steal my password?
- What is a C2 server in malware?

**Embedding Priority:** HIGHEST  
**Tags:** malware, banking-trojan, Sharkbot, Escobar, credential-theft, C2-server, I4C

---

### KO-BANKTROJAN-002
**Chunk ID:** KO-BANKTROJAN-002  
**Parent Topic:** Malware Attacks  
**Subtopic:** Banking Trojans  
**Title:** Browser Injection and Fund Siphoning by Banking Trojans  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** BankingTrojans(Malware)stealingconfidentialinformationtodefraudcitizens.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** April 21, 2022  
**Trust Score:** 10/10  

**Summary:** Activated Banking Trojans inject modified fake login pages into the victim's browser to harvest credentials and OTPs, then siphon funds through unauthorized transactions.

**Detailed Context:** The most dangerous phase of a Banking Trojan attack occurs when the user attempts to log into their bank. After the malware detects the user navigating to a targeted banking domain (as defined by its C2-supplied configuration file), the malicious server sends a modified counterfeit page that is seamlessly injected into the user's browser in real-time. The fake page is a perfect visual replica of the legitimate banking site, effectively tricking the user into believing they are interacting with their actual bank. This technique is called a Man-in-the-Browser (MitB) attack. The modified page prompts the user to enter their most sensitive information — online banking credentials (username, password), credit/debit card numbers, PINs, and OTPs. In Sharkbot's case specifically, the malware also employs an Automated Transfer System (ATS) that can autonomously fill in transfer forms using harvested credentials and intercepted OTPs, executing unauthorized transfers to money mule accounts without requiring the attacker to be online in real-time. I4C notes that Sharkbot's ATS functionality was specifically engineered to circumvent mobile banking security measures deployed by Indian banks including RSA SecureID and the SafeNet authentication frameworks.

**Keywords:** Page injection, browser injection, Man-in-the-Browser, MitB, credential theft, account takeover, ATS, Sharkbot, mule accounts, I4C

**Scam Type:** Malware Injection  
**Fraud Category:** Account Takeover / Financial Fraud  
**Attack Stage:** Overlay Injection → Credential Harvesting → OTP Interception → Autonomous Fund Transfer  
**Attack Vector:** Browser Injection, Man-in-the-Browser  
**Communication Channel:** Intercepted web traffic  
**Technology Used:** Web Injection, Man-in-the-Browser (MitB), ATS  

**Psychological Triggers:**
- Habit of entering credentials automatically when seeing a familiar login screen
- Complete visual deception by a perfect UI replica

**Victim Profile:** Users who rely on mobile and web banking but have compromised devices from trojan infection.

**Detection Signals:**
- Slight delays when loading a banking login page as the malware fetches the fake overlay
- The banking app requesting credentials when it normally uses biometric login

**Red Flags:**
- A banking page asking for excessive information it normally doesn't require (ATM PIN on web login)
- Receiving OTPs for transactions you did not initiate immediately after logging in
- Funds missing from account despite no transaction confirmation on your device

**Prevention Steps:**
1. Always use Two-Factor Authentication and all security features provided by your bank
2. Update anti-malware and anti-virus software and conduct regular scans
3. Deploy traffic filtering solutions that monitor for suspicious network logs
4. Avoid downloading software from unofficial sources
5. Enable real-time transaction alerts from your bank via SMS and app notifications
6. Contact your bank immediately if you notice any unexpected account activity

**Recovery Steps:**
1. Alert the bank immediately to freeze accounts if you suspect you entered credentials on a fake page
2. Report to cybercrime.gov.in and file a complaint with 1930

**Official Guidance:** "Always use Two-Factor Authentication / MFA and all the security features provided by your bank." — I4C Banking Trojan Advisory, April 2022

**Questions This Chunk Answers:**
- How does a trojan change the banking website I am looking at?
- Why did my bank website suddenly ask for my ATM PIN?
- How do hackers steal money after I get a virus on my phone?
- What is Man-in-the-Browser attack?

**Embedding Priority:** HIGH  
**Tags:** banking-trojan, web-injection, MitB, ATS, credential-harvesting, Sharkbot, I4C

---

### KO-LOTTERY-001
**Chunk ID:** KO-LOTTERY-001  
**Parent Topic:** Advance Fee Fraud  
**Subtopic:** Fake Lottery Scams  
**Title:** KBC WhatsApp Lottery Fraud — Fake Prize Notifications from International Numbers  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** CybercrimeInformation-132.pdf  
**Source Authority:** I4C / TAU / MHA  
**Authority Level:** Tier 1  
**Publication Date:** September 20, 2021  
**Trust Score:** 10/10  

**Summary:** Fraudsters misuse the KBC brand by sending fake WhatsApp lottery win messages from +92 and international numbers, promising ₹25-75 lakh prizes to extort processing fees from victims.

**Detailed Context:** According to complaints reported on the National Cybercrime Reporting Portal (NCRP), a widespread scam leverages the popularity of Kaun Banega Crorepati (KBC). Fraudsters aggressively circulate messages across WhatsApp, Telegram, and social media announcing massive lottery wins — typically ₹25 lakh, ₹50 lakh, or ₹75 lakh — to random recipients. These messages are generally sent from international phone numbers beginning with +92 (Pakistan), +00, or +11 to obscure the attackers' location. The messages include compelling images and posters depicting KBC branding and lottery win certificates. A phone number is provided for the victim to call to claim their prize. When victims call, fraudsters confidently identify themselves as official KBC team members, exploiting trust in the well-known Sony LIV/Star TV brand. Once communication is established, the scam moves to the extortion phase: the fraudster informs the victim that to receive the massive payout, they must first pay a refundable amount for lottery processing, customs duty, or GST. These fees are typically ₹500 to ₹10,000 initially, escalating with each payment. Believing the message to be legitimate — especially when combined with official-looking certificates featuring Amitabh Bachchan's photo — many victims fall prey. I4C notes that complaints about this specific fraud pattern exceeded 2,500 in a single quarter, with victims across rural and urban India.

**Keywords:** KBC, Kaun Banega Crorepati, WhatsApp lottery, advance fee, +92 number, Pakistan number, fake certificate, GST fraud, NCRP, I4C, September 2021

**Scam Type:** Advance Fee Scam  
**Fraud Category:** Lottery Fraud  
**Attack Stage:** Initial Contact → Trust Building via Fake Certificates → Fee Extortion → Disappearance  
**Attack Vector:** WhatsApp, Telegram  
**Communication Channel:** WhatsApp, Phone Calls  
**Technology Used:** Messaging Apps, Image editing for fake certificates  

**Psychological Triggers:**
- Greed — promise of a massive unearned payout
- Authority — impersonating famous KBC brand and Amitabh Bachchan
- Excitement and euphoria of winning a lottery

**Victim Profile:** General citizens, often from lower-income or rural demographics, familiar with the KBC show but unaware of how official lotteries operate.

**Detection Signals:**
- Receiving a lottery win notification for a contest you never entered
- Messages from +92 (Pakistan) or other strange international dialing codes about an Indian lottery

**Red Flags:**
- Being asked to pay money upfront to receive a larger prize amount
- Images of lottery tickets featuring pictures of celebrities and politicians
- The sender insists on communicating only via WhatsApp voice calls rather than regular calls

**Prevention Steps:**
1. Avoid responding to any communication offering lotteries or giveaways — offers too good to be true are always false
2. Avoid establishing contact with unknown persons on messaging apps
3. Scrutinize senders of messages and block suspicious international numbers immediately
4. Never send money to unknown persons without confirming identity and credibility
5. Understand that legitimate lotteries deduct taxes from winnings — they never ask you to pay taxes upfront

**Recovery Steps:**
1. If bank account details have been shared, alert your bank immediately
2. Report to cybercrime.gov.in with all screenshots and transaction details

**Official Guidance:** "Avoid responding to any such communication offering lotteries, giveaways, etc. as these offers are too good to be true." — I4C CybercrimeInformation-132, September 2021

**Questions This Chunk Answers:**
- Is the KBC WhatsApp lottery message real?
- Why am I getting WhatsApp messages from +92 numbers about winning 25 lakhs?
- Do I have to pay GST to claim a KBC lottery prize?
- How do I verify if I really won a KBC lottery?

**Embedding Priority:** HIGHEST  
**Tags:** KBC, lottery-fraud, WhatsApp-scam, advance-fee, +92-numbers, I4C, NCRP

---

### KO-LOTTERY-002
**Chunk ID:** KO-LOTTERY-002  
**Parent Topic:** Advance Fee Fraud  
**Subtopic:** Fake Lottery Scams  
**Title:** Escalation and Identity Theft in KBC-Style Advance Fee Lottery Scams  
**Chunk Number:** 2  
**Total Chunks:** 2  
**Source Documents:** CybercrimeInformation-132.pdf  
**Source Authority:** I4C / TAU / MHA  
**Authority Level:** Tier 1  
**Publication Date:** September 20, 2021  
**Trust Score:** 10/10  

**Summary:** After an initial payment, lottery fraudsters exploit sunk cost psychology to escalate fee demands continuously through fabricated RBI clearances and income tax fees, while also stealing victims' identity documents.

**Detailed Context:** The core mechanism of KBC Lottery Fraud relies on the sunk cost fallacy. The scam does not end when the victim pays the first refundable processing fee. This initial payment signals to the fraudsters that the victim is compliant. Once the first deposit is made, fraudsters immediately escalate the extortion by inventing a continuous stream of new fabricated reasons for further payments: currency conversion fees, RBI clearance charges, anti-money laundering certificates, income tax hold clearance, or bribes for bank managers to release the funds. Because the victim has already invested money, they are psychologically driven to pay subsequent larger fees in hopes of recovering their initial investment and securing the massive prize. This cycle continues until the victim runs out of money, attempts to borrow from family, or finally realizes it is a scam. By the time the deception is uncovered, financial damage is often severe — I4C documents average per-victim losses of ₹15,000 to ₹2 lakh in this fraud category. Furthermore, the fraudsters collect the victim's sensitive bank details and identity documents (Aadhaar, PAN, bank account numbers) during the verification process, putting victims at severe risk of future identity theft, unauthorized loans, and secondary fraud using their credentials.

**Keywords:** Sunk cost fallacy, extortion escalation, fake RBI clearance, identity theft, endless demands, Aadhaar theft, PAN theft, I4C

**Scam Type:** Advance Fee Scam  
**Fraud Category:** Lottery Fraud / Identity Theft  
**Attack Stage:** Escalation → Continuous Extortion → Identity Compromise  
**Attack Vector:** Phone Calls, WhatsApp  
**Communication Channel:** Voice Calls, WhatsApp  
**Technology Used:** Digital Wallets, Bank Transfers, UPI  

**Psychological Triggers:**
- Sunk cost fallacy — reluctance to abandon investment
- Fear of Missing Out on the massive prize over a small additional fee
- False urgency — prize expires if fee is not paid immediately

**Victim Profile:** Individuals who have already paid an initial fee to scammers and are desperate to recoup losses.

**Detection Signals:**
- Processing rules constantly change after payments are made
- Scammers become aggressive or threatening when victim hesitates to pay the next fee

**Red Flags:**
- Requests for money to clear RBI hurdles or Income Tax hold-ups
- Being asked to share Aadhaar cards, PAN cards, or banking passwords to verify lottery transfer
- Fraudsters refusing to deduct required fees directly from the total winning amount

**Prevention Steps:**
1. Avoid sending money to unknown persons regardless of what they promise in return
2. Never share sensitive identity documents (Aadhaar, PAN) with unverified callers
3. Understand that the RBI does not directly contact citizens to clear lottery funds
4. Stop communicating with fraudsters immediately upon the first demand for an advance fee
5. Educate family members about the sunk cost fallacy and advance fee fraud mechanics

**Recovery Steps:**
1. Alert your bank immediately if you have shared account details or transferred money
2. Report escalating demands to cybercrime.gov.in with all chat screenshots and transaction IDs

**Official Guidance:** "If you have already given the fraudsters your bank account details, alert your bank immediately." — I4C CybercrimeInformation-132

**Questions This Chunk Answers:**
- Why does the lottery caller keep asking for more money for clearance?
- What happens if I send my PAN card to a WhatsApp lottery number?
- How do I stop a lottery scammer who won't stop calling for fees?
- What is the sunk cost fallacy in fraud?

**Embedding Priority:** HIGH  
**Tags:** advance-fee-fraud, extortion, sunk-cost, identity-theft, Aadhaar, PAN, I4C

---

### KO-USBDROP-001
**Chunk ID:** KO-USBDROP-001  
**Parent Topic:** Physical Cyber Attacks  
**Subtopic:** Malicious Hardware  
**Title:** USB Drop Attacks — Malicious Hardware for Keystroke Injection and Data Destruction  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation-147.pdf  
**Source Authority:** I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** January 25, 2022  
**Trust Score:** 10/10  

**Summary:** Cybercriminals plant infected USB drives in public spaces or mail them as fake gifts to execute keystroke injection, deploy ransomware, or cause permanent electrical destruction of computers.

**Detailed Context:** A USB drop attack is a physical cyber threat where cybercriminals strategically place malicious USB devices in locations where a target is likely to find and plug them into a computer. This attack can be precisely targeted at a specific organization (leaving a drive in a company parking lot) or distributed randomly. In an evolution of this tactic, criminals are mailing ransomware-infected USB flash drives directly to employees, impersonating government departments or reputed companies, often disguising malicious USBs alongside fake gift cards claiming to be from Amazon or eBay. Once a victim plugs the infected USB into their system, various exploitation methods are triggered. The most concerning is the BadUSB technique: attackers reprogram the USB device's internal microcontroller so the computer recognizes the flash drive as a Human Interface Device (keyboard). The USB then automatically injects rapid malicious keystrokes that download malware, disable antivirus, or deploy ransomware — all in milliseconds before the user realizes what happened. Alternatively, attackers reprogram the USB firmware to silently execute malicious actions in the background: downloading payloads, exfiltrating data, or deploying cryptocurrency miners. Furthermore, physical USB-based electrical attacks (USB Killers) store power from the computer's USB lines in internal capacitors until reaching a critical level, then aggressively discharge back through the data lines, causing severe and permanent damage to the motherboard — effectively destroying the computer. I4C specifically documents cases where USB Killer devices were mailed to IT department employees of Indian companies, resulting in permanent hardware damage.

**Keywords:** USB drop attack, BadUSB, physical cybercrime, firmware reprogramming, keystroke injection, USB killer, ransomware delivery, air-gapped systems, I4C, January 2022

**Scam Type:** Physical Malware Delivery  
**Fraud Category:** Network Intrusion / Hardware Destruction  
**Attack Stage:** Physical Delivery → Hardware Interaction → Payload Execution  
**Attack Vector:** Malicious Hardware (USB)  
**Communication Channel:** Physical Mail, Dropped Items in public spaces  
**Technology Used:** BadUSB firmware, Microcontroller injection, High-voltage capacitors  

**Psychological Triggers:**
- Curiosity about what is on a found drive
- Greed — receiving a free gift card and promotional USB in the mail
- Trust — believing a package is from a reputable source like Amazon

**Victim Profile:** Corporate employees, government workers, or general citizens who find stray USBs or receive unsolicited tech gifts.

**Detection Signals:**
- Computer detects a new keyboard being connected when a flash drive is plugged in
- Command prompt windows briefly flashing on screen immediately after inserting a USB

**Red Flags:**
- Finding a USB drive labeled Confidential HR Salaries or Layoff List in a public area
- Receiving an unsolicited package containing a cheap USB drive with a gift card requiring the drive to activate
- A USB drive that is unusually thick or heavy (potential USB Killer)

**Prevention Steps:**
1. Never insert USB drives from unknown sources even if they are addressed to you in the post
2. Disable autorun and autoplay features on all devices to prevent automatic execution
3. Educate employees about the severe dangers of plugging in strange USB devices found in or near the office
4. Keep systems updated with the latest OS security patches
5. Use an updated antivirus and anti-malware program to scan all external media before use
6. Malware analysis of suspicious drives should only be done in isolated air-gapped virtual machines

**Recovery Steps:**
1. Disconnect the infected machine from the network immediately to prevent lateral movement
2. Report physical receipt of malicious hardware to corporate security and cybercrime.gov.in

**Official Guidance:** "Disable autorun features on your devices to keep malicious code from automatically executing when you plug in a device." — I4C CybercrimeInformation-147, January 2022

**Questions This Chunk Answers:**
- Is it safe to plug in a USB drive I found on the ground?
- How can a USB drive destroy a computer?
- What happens if I plug in a free USB drive I got in the mail?
- What is a BadUSB attack?

**Embedding Priority:** HIGH  
**Tags:** USB-drop, BadUSB, ransomware, physical-security, USB-killer, I4C

---

### KO-BIZPARTNER-001
**Chunk ID:** KO-BIZPARTNER-001  
**Parent Topic:** Advance Fee Fraud  
**Subtopic:** Fake Business Proposals  
**Title:** Fraudulent Business Partnership Scams — Fake Foreign Investors and Customs Fees  
**Chunk Number:** 1  
**Total Chunks:** 1  
**Source Documents:** CybercrimeInformation125.pdf  
**Source Authority:** I4C / TAU / MHA  
**Authority Level:** Tier 1  
**Publication Date:** July 16, 2021  
**Trust Score:** 10/10  

**Summary:** Fraudsters impersonate wealthy foreign investors or executives offering fake business partnerships, extorting victims for customs taxes, documentation costs, and RBI clearance fees to release non-existent funds.

**Detailed Context:** Cybercriminals execute lucrative Business Partnership scams by circulating targeted email messages and leveraging social media platforms. The fraudster impersonates an affluent individual — a foreign investor, a doctor, or an executive from an international company (e.g., claiming affiliation with Syrian Petroleum Company, foreign oil corporations, or international NGOs). They approach the victim with an enticing business proposal claiming they need a trusted Indian partner to manage a massive investment, often quoting figures in millions of dollars or crores of rupees. The emails are carefully crafted with formal language, urging absolute confidentiality and rapid responses. Fraudsters claim they will provide large capital for the victim to set up and manage a business locally. However, a critical hurdle is introduced: to facilitate the massive international fund transfer, the victim must first cover administrative costs. The perpetrators direct victims to deposit money into specified bank accounts under the guise of processing documentation, paying customs taxes, anti-money laundering clearance, or other fabricated legal fees necessary to release the main funds. To further legitimize the scam and build a profile for future fraud, they demand the victim's bank details and personal identity documents. Once the victim transfers the initial requested amount, the fraudsters immediately sever contact. I4C notes that multiple waves of follow-up demands are common before final abandonment: the Nigerian Prince variant of this fraud (also called 419 fraud) follows the same pattern as sophisticated Indian business partnership scams.

**Keywords:** Business partnership scam, fake investor, advance fee fraud, 419 fraud, customs tax, documentation fee, international transfer, Nigerian Prince, I4C, July 2021

**Scam Type:** Advance Fee Scam  
**Fraud Category:** Investment Fraud / Extortion  
**Attack Stage:** Cold Outreach → False Proposal → Identity Collection → Fee Extortion → Abandonment  
**Attack Vector:** Email, Social Media, SMS  
**Communication Channel:** Email, WhatsApp, SMS  
**Technology Used:** Spoofed emails, Fake corporate identities  

**Psychological Triggers:**
- Greed — prospect of managing millions of dollars
- Ego — being specifically selected as a trusted partner
- Urgency — sender demands action within 14 working days

**Victim Profile:** Professionals, small business owners, and individuals seeking investment capital or lucrative business opportunities.

**Detection Signals:**
- Receiving unsolicited business proposals from foreign entities offering massive investments with no prior relationship
- Emails containing poor grammar despite claiming to be from high-level corporate executives

**Red Flags:**
- The investor requires you to pay upfront fees to release their investment money
- Requests to maintain absolute confidentiality regarding the pending transaction
- The sender uses free email services for multi-million dollar corporate communications

**Prevention Steps:**
1. Always scrutinize the sender of an email or text if you do not know them personally
2. Conduct independent due diligence on the company and individual supposedly offering the partnership
3. Never send money to any unknown person without confirming their identity and credibility
4. Never share banking details or identity documents with unverified online contacts
5. Verify that any international business partner is registered with the relevant country's corporate registry

**Recovery Steps:**
1. If you receive threats after stopping cooperation, alert police immediately
2. Alert your bank immediately if you have provided account details to prevent unauthorized debits

**Official Guidance:** "Avoid sending money to any unknown person without confirming their identity and credibility." — I4C CybercrimeInformation-125, July 2021

**Questions This Chunk Answers:**
- Why is a foreign investor emailing me to start a business in India?
- Is it normal to pay customs tax to receive international investment funds?
- How does the fake business partner scam work?
- What is 419 fraud or Nigerian Prince scam?

**Embedding Priority:** HIGH  
**Tags:** business-scam, fake-investor, advance-fee, 419-fraud, email-fraud, I4C

---

### KO-MATRIMONY-001
**Chunk ID:** KO-MATRIMONY-001  
**Parent Topic:** Social Engineering Fraud  
**Subtopic:** Romance and Matrimony Scams  
**Title:** Fake Profiles on Matrimonial Platforms — Initial Targeting and Trust Building  
**Chunk Number:** 1  
**Total Chunks:** 3  
**Source Documents:** ADVISORY-Matriminy Scam.pdf  
**Source Authority:** NCTAU / I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** October 31, 2025  
**Trust Score:** 10/10  

**Summary:** Fraudsters create elaborate fake profiles on Indian matrimonial platforms and dating apps, stealing identities of successful professionals to specifically target high-income individuals seeking marriage partners.

**Detailed Context:** NCTAU identified a significant surge in misuse of both traditional matrimony platforms (Jeevansaathi.com, Shaadi.com, Matrimony.com) and modern dating applications (Tinder, Bumble, OkCupid, Hinge). Fraudsters register on these platforms using completely false identities. The initial phase involves meticulous creation of fake profiles using stolen or digitally morphed photographs harvested from the internet, combined with fabricated personal details — name, age, profession, income — to appear as highly desirable candidates. Scammers proactively initiate contact with genuine users, specifically targeting high-income groups using the platform's advanced search filters for age, income, and profession. They present themselves as highly successful well-settled professionals — claiming to be working abroad (UK, USA, Australia), serving in the armed forces, or holding senior positions in multinational companies. This calculated targeting ensures they focus their efforts on individuals who are not only seeking marriage but also possess the financial resources they intend to exploit. NCTAU notes that in India, matrimonial fraud disproportionately victimizes women aged 28-45 from upper-middle-class backgrounds whose families are active on multiple matrimonial platforms simultaneously, as scammers use cross-platform data to build detailed profiles of their targets before initiating contact. The elaborate groundwork investment — sometimes weeks of daily communication — is justified by the high financial yield per victim in matrimonial fraud, which I4C estimates at ₹2 lakh to ₹50 lakh per case.

**Keywords:** Matrimonial scam, fake profiles, dating apps, stolen photographs, high-income targeting, Shaadi.com, Tinder, NCTAU, October 2025

**Scam Type:** Romance Scam  
**Fraud Category:** Social Engineering / Pig Butchering  
**Attack Stage:** Profile Creation → Target Identification → Initial Contact → Trust Building  
**Attack Vector:** Matrimonial and Dating Platforms  
**Communication Channel:** Matrimonial Apps, WhatsApp, Instagram  
**Technology Used:** Stolen/morphed photographs, Advanced platform search filters  

**Psychological Triggers:**
- Desire for companionship and marriage
- Trust in platform vetting processes
- Flattery and romantic attention from an apparently ideal partner

**Victim Profile:** High-income individuals on matrimonial platforms, particularly women aged 28-45 and their families.

**Detection Signals:**
- Profile photos appear too perfect or professionally shot in all photos
- The person's stated income and profession are exceptionally high and unverifiable

**Red Flags:**
- No verifiable social media footprint outside the matrimonial platform
- Claims to work abroad but is available for chat at unusual hours inconsistent with the claimed timezone
- Profile was recently created on the platform despite the person claiming long-term membership

**Prevention Steps:**
1. Conduct a reverse image search on all profile photos before engaging seriously
2. Verify the person's professional credentials through LinkedIn or official company directories
3. Insist on a video call before any emotional investment — a genuine person will readily agree
4. Never share financial information with someone you have only met online regardless of the duration of the relationship
5. Use only TRAI-registered and RBI-verified matrimonial platforms with active fraud monitoring

**Recovery Steps:**
1. Report fraudulent profiles to the matrimonial platform immediately for removal
2. If financial fraud occurred, report to cybercrime.gov.in and call 1930

**Official Guidance:** "Verify the identity of prospective partners through video calls and independent verification before developing serious emotional or financial commitments." — NCTAU Matrimony Scam Advisory, October 2025

**Questions This Chunk Answers:**
- How do scammers create fake profiles on Shaadi.com and Jeevansaathi?
- Who gets targeted on matrimonial platforms by scammers?
- How do I verify if a matrimonial profile is real?
- What does a typical fake matrimonial profile look like?

**Embedding Priority:** HIGHEST  
**Tags:** matrimonial-scam, romance-fraud, fake-profiles, Shaadi.com, Tinder, NCTAU

---

### KO-MATRIMONY-002
**Chunk ID:** KO-MATRIMONY-002  
**Parent Topic:** Social Engineering Fraud  
**Subtopic:** Romance and Matrimony Scams  
**Title:** Financial Extraction Phase of Matrimony Scams — Emergency Appeals and Gift Customs Fraud  
**Chunk Number:** 2  
**Total Chunks:** 3  
**Source Documents:** ADVISORY-Matriminy Scam.pdf  
**Source Authority:** NCTAU / I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** October 31, 2025  
**Trust Score:** 10/10  

**Summary:** After building romantic trust over weeks or months, matrimonial fraudsters introduce emergency financial needs or lucrative gift packages requiring customs clearance fees to extract large sums from victims.

**Detailed Context:** Once the fraudster has established deep emotional trust and romantic attachment over weeks or months of daily communication, they introduce the financial extraction phase. This phase typically begins with an emotionally devastating emergency narrative: the person claims to be in a medical crisis (serious accident, heart surgery, cancer treatment) requiring immediate funds because they cannot access their foreign bank account due to regulatory restrictions. Alternatively, the fraudster claims they are sending an extremely valuable gift — luxury jewelry, expensive electronics, foreign currency, or gold — to the victim, and the victim receives a convincing fake courier notification requiring customs clearance payment, GST, or FEMA compliance fees to release the package. In the most sophisticated variant, the fraudster claims to be traveling to India to meet the victim for the first time but is detained at the airport for a currency declaration issue or immigration fee that must be paid urgently. Each scenario is designed to exploit the victim's genuine emotional attachment — at this stage, refusing the request feels like abandoning someone they love. NCTAU's Advisory documents that the average emotional grooming period before the first financial request is 6-8 weeks in matrimonial scams (compared to 2-4 weeks in general romance scams on social media), reflecting the higher financial yields justifying the longer investment. After the first payment, the fraudster introduces a second emergency, a third, and so on — applying the same escalation dynamics as advance fee fraud.

**Keywords:** Matrimonial fraud, emergency appeal, customs clearance, gift package fraud, airport detention, FEMA fees, emotional manipulation, NCTAU

**Scam Type:** Romance Scam  
**Fraud Category:** Advance Fee Fraud / Social Engineering  
**Attack Stage:** Financial Request → Emergency Escalation → Continuous Extraction  
**Attack Vector:** WhatsApp, Phone Calls  
**Communication Channel:** WhatsApp, Phone Calls, Fake Courier Notifications  
**Technology Used:** Fake courier tracking websites, Fake customs notifications  

**Psychological Triggers:**
- Emotional attachment making refusal feel like abandonment
- Urgency of a medical or legal emergency
- Fear of losing the relationship if the request is denied

**Victim Profile:** Individuals who have been in extended emotional/romantic communication with the fraudster for weeks or months.

**Detection Signals:**
- The first financial request arrives after an extended period of purely romantic communication
- The emergency is framed in a way that prevents any independent verification

**Red Flags:**
- A medical emergency that requires international wire transfer rather than local hospital payment
- Customs clearance fees for gifts being demanded via UPI or crypto rather than through official customs channels
- The person is always in a situation that prevents a video call during emergencies

**Prevention Steps:**
1. Be highly suspicious of any financial request from a person you have only met online regardless of emotional closeness
2. Verify any claimed emergency independently by contacting hospitals, embassies, or official agencies directly
3. Never pay customs clearance fees to individuals — all genuine customs fees are paid through official government portals
4. Consult a trusted family member or friend before making any financial transfer to an online romantic interest
5. Report the suspected fraud to cybercrime.gov.in immediately even before the financial request is acted upon

**Recovery Steps:**
1. Stop all financial transfers immediately and cease communication with the fraudster
2. Report to cybercrime.gov.in and call 1930 with all transaction records and chat history

**Official Guidance:** "No legitimate partner seeking marriage will ask for money through informal channels; any such request is a definitive indicator of fraud." — NCTAU Matrimony Scam Advisory, October 2025

**Questions This Chunk Answers:**
- Why is my online matrimonial match asking me for money for a medical emergency?
- How do customs package scams work in matrimonial fraud?
- Is it normal for someone I met on a marriage site to ask for customs clearance money?
- What should I do if my online romantic interest asks for money?

**Embedding Priority:** HIGH  
**Tags:** matrimonial-fraud, advance-fee, customs-scam, emergency-appeal, NCTAU

---

### KO-MATRIMONY-003
**Chunk ID:** KO-MATRIMONY-003  
**Parent Topic:** Social Engineering Fraud  
**Subtopic:** Romance and Matrimony Scams  
**Title:** Prevention, Red Flags, and Recovery from Matrimonial Platform Fraud  
**Chunk Number:** 3  
**Total Chunks:** 3  
**Source Documents:** ADVISORY-Matriminy Scam.pdf  
**Source Authority:** NCTAU / I4C / MHA  
**Authority Level:** Tier 1  
**Publication Date:** October 31, 2025  
**Trust Score:** 10/10  

**Summary:** NCTAU's comprehensive guidance on detecting matrimonial scam red flags, protecting oneself from emotional manipulation, and recovering from financial losses through proper reporting channels.

**Detailed Context:** NCTAU Advisory provides specific detection signals and prevention strategies for matrimonial platform fraud that go beyond general romance scam awareness. The key distinguishing features of matrimonial fraud include: the scammer specifically claims to want to get married (not just a relationship) to exploit the seriousness of matrimonial platforms and family involvement; the family of the scammer (parents, siblings) may also join calls or WhatsApp groups to create an elaborate false family environment; fake horoscopes and kundali matching reports are presented to a traditional family; and the fraudster invests heavily in understanding the victim's family's specific requirements for a match. NCTAU specifically warns about the use of WhatsApp account rental infrastructure: fraudsters operating matrimonial scams from abroad use rented Indian WhatsApp numbers to appear as a domestic contact, making international call charges inconsistent with a claimed local location. For recovery, victims must act within the critical 24-hour window: calling the cybercrime helpline at 1930 for immediate bank transaction holds, filing a complaint on cybercrime.gov.in with complete transaction and communication evidence, and reporting the fraudulent profile to the matrimonial platform for immediate suspension. NCTAU emphasizes that shame and social stigma prevent many matrimonial fraud victims from reporting — overcoming this is essential for pursuing legal remedy and preventing other victims.

**Keywords:** NCTAU matrimonial fraud, WhatsApp rental, fake family, kundali fraud, 1930 helpline, 24-hour window, social stigma, October 2025

**Scam Type:** Romance Scam  
**Fraud Category:** Social Engineering / Financial Fraud  
**Attack Stage:** Discovery → Recovery → Reporting  
**Attack Vector:** Matrimonial and Dating Platforms  
**Communication Channel:** WhatsApp, Matrimonial Platforms  
**Technology Used:** WhatsApp number rental, Fake family profiles  

**Psychological Triggers:**
- Social stigma preventing victims from reporting fraud
- Denial and continued hope that the relationship is real
- Shame of having been deceived despite family involvement

**Victim Profile:** Victims of extended matrimonial fraud who have made multiple financial transfers.

**Detection Signals:**
- WhatsApp number does not match the claimed location's country code despite claiming to be in India
- Family members of the match also joined video calls but always appeared via audio only

**Red Flags:**
- A perfect match who is never available for an in-person meeting despite claiming to be in the same city
- Fake horoscopes or kundali reports provided to legitimize the match
- WhatsApp profile shows Last Seen timestamps inconsistent with their claimed time zone

**Prevention Steps:**
1. Always insist on meeting in person at a public place before any serious commitment
2. Verify the match's identity through official government ID documents shared through a trusted intermediary
3. Be wary of any match who involves their family quickly but refuses in-person meetings
4. Never share financial information even after a long period of digital communication
5. Use reverse image search on all profile and family photos provided by the match

**Recovery Steps:**
1. Call 1930 within 24 hours of any financial fraud for emergency transaction hold
2. File a detailed complaint on cybercrime.gov.in with complete transaction and communication evidence
3. Report the fraudulent profile to the matrimonial platform for immediate suspension and to prevent further victimization

**Official Guidance:** "Do not be embarrassed to report matrimonial fraud. Prompt reporting within 24 hours significantly improves the chances of recovering transferred funds." — NCTAU Matrimony Scam Advisory, October 2025

**Questions This Chunk Answers:**
- How do I report a matrimonial fraud to police?
- Why do matrimonial scammers involve fake family members?
- What is the first thing to do after realizing I was scammed on a matrimonial site?
- How can I recover money lost in a matrimonial scam?

**Embedding Priority:** HIGH  
**Tags:** matrimonial-fraud, reporting, recovery, 1930-helpline, NCTAU, cybercrime.gov.in

---

### KO-CALLERSPOOF-001
**Chunk ID:** KO-CALLERSPOOF-001  
**Parent Topic:** Social Engineering  
**Subtopic:** Vishing and Caller ID Spoofing  
**Title:** Caller ID Spoofing — VoIP Manipulation to Impersonate Banks and Government  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** CybercriminalsusingCallerIDSpoofingtoperpetrateCybercrime.pdf  
**Source Authority:** I4C / NCRB  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9/10  

**Summary:** Fraudsters use VoIP-based Caller ID spoofing to make calls appear to originate from trusted institutions like banks, police, or RBI to extract sensitive information and authorize fraudulent transfers.

**Detailed Context:** Caller ID spoofing is a prevalent social engineering tactic where cybercriminals deliberately falsify the telephone number transmitted as the Caller ID to disguise their true identity. By leveraging Voice over Internet Protocol (VoIP) services and specialized spoofing software, attackers can make calls appear to originate from a victim's bank, local police department, government agency, or well-known service provider. This manipulation exploits the inherent trust individuals place in the Caller ID display. The attack mechanics involve a high-pressure vishing (voice phishing) script. Once the victim answers, believing they are speaking to a legitimate authority, the fraudster creates a fabricated sense of urgency: fraudulent activity on the victim's account, an impending arrest warrant, or a critical issue with a tax return. The spoofed number lends extreme credibility to these claims. Under duress, the victim is coerced into providing sensitive PII, banking details, OTPs, or directly transferring funds to secure holding accounts. Because the call originates from standard telecom networks globally, tracking the true source of the spoofed call is technically challenging for local law enforcement, making it a highly effective and low-risk vector for transnational cybercrime syndicates. I4C notes that the combination of Caller ID spoofing with digital arrest narratives (appearing to call from a police station number) has been particularly devastating in India.

**Keywords:** Caller ID spoofing, vishing, VoIP, impersonation, social engineering, PII, OTP theft, digital arrest, I4C

**Scam Type:** Vishing / Voice Phishing  
**Fraud Category:** Social Engineering and Impersonation  
**Attack Stage:** Initial Contact → Authority Establishment → Urgency Creation → Financial Fraud  
**Attack Vector:** Phone call via VoIP Spoofing  
**Communication Channel:** Cellular Network, VoIP  
**Technology Used:** PBX Systems, SIP trunking, VoIP Spoofing Apps  

**Psychological Triggers:**
- Authority bias — trusting the Bank or Police caller ID
- Urgency and fear of financial loss or legal consequences
- Cognitive reliance on Caller ID as a verification tool

**Victim Profile:** General citizens, particularly the elderly or less technologically savvy, and corporate employees targeted for internal credentials.

**Detection Signals:**
- The caller demands immediate action, payment, or sensitive information on the very first contact
- Audio quality has slight delays or artifacts typical of international VoIP routing

**Red Flags:**
- Caller asks you to verify your password, PIN, or OTP — which legitimate banks never request over the phone
- Caller threatens immediate arrest, account suspension, or legal action if you do not comply during the call
- Caller instructs you not to hang up or speak to anyone else while making a transfer

**Prevention Steps:**
1. Never trust the Caller ID display implicitly — phone numbers can be easily spoofed
2. If an alarming call arrives from an institution, hang up immediately and dial the official number from their website or the back of your bank card
3. Never share OTPs, PINs, or full passwords over the phone with anyone regardless of who they claim to be
4. Do not engage with automated voice prompts asking you to press a number to speak to a representative about suspicious charges
5. Register your number on the National Do Not Call Registry and use carrier-provided spam blocking applications

**Recovery Steps:**
1. Immediately contact your bank using a known official number to freeze your accounts if any financial information was shared
2. Report the spoofed number and exact time of the call to cybercrime.gov.in

**Official Guidance:** "Treat all unsolicited calls requesting sensitive information with extreme suspicion. Always disconnect and independently verify the caller's identity through official channels." — I4C Caller ID Spoofing Advisory

**Questions This Chunk Answers:**
- How do scammers make my bank's actual phone number appear on my screen?
- What is Caller ID spoofing and how does it work?
- What are the red flags of a spoofed phone call?
- Can police really call me from a police station number to arrest me digitally?

**Embedding Priority:** HIGH  
**Tags:** caller-ID-spoofing, vishing, VoIP, phone-scam, social-engineering, impersonation, I4C

---

### KO-SOCIALBADGE-001
**Chunk ID:** KO-SOCIALBADGE-001  
**Parent Topic:** Social Engineering  
**Subtopic:** Account Takeover  
**Title:** Fake Social Media Verification Badge Phishing — Blue Tick Scam  
**Chunk Number:** 1  
**Total Chunks:** 2  
**Source Documents:** CybercriminalsusingfakeSocialMediaVerificationBadgetostealcredentials.pdf  
**Source Authority:** I4C / NCRB  
**Authority Level:** Tier 1  
**Publication Date:** N/A  
**Trust Score:** 9/10  

**Summary:** Scammers trick social media users into surrendering credentials by offering fake verification badges through phishing links, resulting in complete account takeover and secondary fraud.

**Detailed Context:** The allure of the blue tick or social media verification badge has created a highly effective psychological hook for cybercriminals. Bad actors target influencers, public figures, and general users with phishing campaigns that promise immediate guaranteed account verification. These attacks typically initiate via Direct Messages, SMS, or emails perfectly mimicking the branding of platforms like Instagram, Twitter (X), Facebook, or TikTok. The attack mechanics involve a message stating the account has been reviewed and approved for verification, or warning the user must re-verify to keep their badge. The message contains a link directing the victim to a realistic but fraudulent login portal. To claim the fake verification badge, the user is prompted to enter their username, password, email address, and sometimes their 2FA backup codes. Once the victim inputs this information, cybercriminals immediately harvest the credentials, execute an automated script to log into the real account, change the password, and alter the recovery email — resulting in complete Account Takeover (ATO). The hijacked accounts are then used to perpetrate further scams: cryptocurrency fraud, selling the account on the dark web, or leveraging the original owner's established follower trust to run investment scams. I4C notes that accounts with over 10,000 followers are particularly targeted as they command higher resale prices on underground forums.

**Keywords:** Verification badge, blue tick, phishing, Account Takeover, ATO, social media, Instagram, Twitter, Direct Message, typosquatting, I4C

**Scam Type:** Phishing / Credential Harvesting  
**Fraud Category:** Account Takeover (ATO)  
**Attack Stage:** Lure → Credential Harvesting → Account Hijacking → Monetization  
**Attack Vector:** Direct Messages, Emails, SMS  
**Communication Channel:** Instagram, X (Twitter), Facebook, Email  
**Technology Used:** Phishing kits, Typosquatted domains, Automated login scripts  

**Psychological Triggers:**
- Vanity and desire for social status via blue tick
- Urgency — respond within 24 hours or lose eligibility
- Trust in official-looking platform branding in emails and DMs

**Victim Profile:** Aspiring influencers, small business owners, and active social media users seeking platform validation.

**Detection Signals:**
- Unsolicited messages offering account verification from unverified or newly created accounts
- URLs containing misspellings of the official platform domain

**Red Flags:**
- Platform apparently contacting you via Direct Message rather than through the official in-app notification center
- Link asks for your password — official platforms never require logging in via an external link to receive a badge
- Message demands payment for a verification badge outside the platform's official subscription interface

**Prevention Steps:**
1. Always apply for verification directly through the official settings menu within the social media application
2. Never click on links in emails or DMs claiming to offer, expedite, or threaten removal of a verification badge
3. Enable robust Multi-Factor Authentication using an authenticator app rather than SMS
4. Carefully inspect the sender's email address — official communications use only the platform's verified corporate domains
5. Educate yourself on the specific official verification requirements published by each social media platform

**Recovery Steps:**
1. If credentials were submitted, immediately use the platform's Forgot Password or account recovery tools to regain access
2. Alert your followers and contacts through alternate channels that your account has been compromised

**Official Guidance:** "Social media platforms will never ask for your password or send you an external link via DM to apply for a verification badge. Use only in-app settings." — I4C Social Media Badge Advisory

**Questions This Chunk Answers:**
- How do scammers use the blue tick to steal accounts?
- What does a fake Instagram verification message look like?
- Why do hackers want to steal my social media account?
- How do I get verified on Instagram without getting scammed?

**Embedding Priority:** HIGH  
**Tags:** social-media, phishing, blue-tick, account-takeover, impersonation, I4C, Instagram

---

