# 🍎 Apple Cryptography, Privacy, and Security Documents

An unofficial archive of English-edition Apple security, privacy, and cryptography PDFs: platform security guides, white papers, compliance and transparency reports, and independent protocol analyses.

Currently tracks **78 PDFs** across **17 collections**.

## 📚 Collections

| Collection | PDFs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`Apple_Platform_Security_Guide`](Apple_Platform_Security_Guide/) | 10 | Apple Platform Security editions (2019–2026): hardware security, Secure Enclave, secure boot, encryption, and OS/service protections. | [Apple Support](https://support.apple.com/guide/security/welcome/web) · [Latest PDF](https://help.apple.com/pdf/security/en_US/apple-platform-security-guide.pdf) |
| [`iOS`](iOS/) | 10 | Archived iOS Security guides (2012–2019), published before Apple folded them into Platform Security. | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |
| [`macOS`](macOS/) | 6 | Historical Mac security docs (2008–2018): Mac OS X 10.5/10.6 configuration guides, OS X 10.9/10.11 core technologies, macOS Security Overview for IT, and Apple T2 Security Chip overview. | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |
| [`FaceID`](FaceID/) | 2 | Early Face ID Security guides (Sep & Nov 2017) for iPhone X: TrueDepth camera, attention detection, and Secure Enclave protection. | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |
| [`Personal_Safety_User_Guide`](Personal_Safety_User_Guide/) | 4 | Personal Safety User Guide editions (2022–2026): Safety Check, reviewing account/device/location access, and AirTag unwanted-tracking guidance. | [Apple Support](https://support.apple.com/guide/personal-safety/welcome/web) · [Latest PDF](https://help.apple.com/pdf/personal-safety/en_US/personal-safety-user-guide.pdf) |
| [`iMessage_PQ3`](iMessage_PQ3/) | 2 | Independent security analyses of iMessage PQ3 (hybrid ECDH + Kyber/ML-KEM): reductionist proof (Stebila, Univ. of Waterloo) and formal Tamarin verification (Basin, Linker, Sasse). | [Apple Security Research](https://security.apple.com/blog/imessage-pq3/) |
| [`Private_Cloud_Compute`](Private_Cloud_Compute/) | 2 | Ernst & Young SOC 3 assurance reports on Apple's Private Cloud Compute Provisioning System (Nov 2024–Oct 2025 and May 2025–Apr 2026). | [Apple Security Research](https://security.apple.com/blog/private-cloud-compute/) · [SOC 3 Reports](https://support.apple.com/guide/certifications/apple-private-cloud-compute-soc-3-audit-apc95a31b9d8/web) |
| [`iCloud_Private_Relay`](iCloud_Private_Relay/) | 1 | iCloud Private Relay overview (Dec 2021): dual-hop relay design, QUIC/MASQUE, Oblivious DNS over HTTPS (ODoH), and RSA blind signatures. | [Apple Privacy Features](https://www.apple.com/privacy/features/) |
| [`Differential_Privacy`](Differential_Privacy/) | 2 | Apple's overview and 2017 *Learning with Privacy at Scale* paper on local differential privacy (Count Mean Sketch, Hadamard CMS, Sequence Fragment Puzzle). | [Apple Privacy Features](https://www.apple.com/privacy/features/) · [Apple ML Research](https://machinelearning.apple.com/research/learning-with-privacy-at-scale) |
| [`Audio_Intelligence_Privacy`](Audio_Intelligence_Privacy/) | 1 | Audio Intelligence Privacy Overview (Sep 2026) for Apple Watch (S11 chip and Secure Exclave): Siri Recap, Live Rewind, Shazam, and Sound Recognition. | [Apple Privacy Features](https://www.apple.com/privacy/features/) |
| [`Vision_Pro_Privacy`](Vision_Pro_Privacy/) | 1 | Apple Vision Pro Privacy Overview (Feb 2024): Optic ID, eye-input isolation, surroundings data, Persona, EyeSight, and Guest User. | [Apple Privacy](https://www.apple.com/privacy/) |
| [`Privacy_White_Papers`](Privacy_White_Papers/) | 6 | Feature and ecosystem privacy overviews (2019–2025): Safari, Location Services, Sign in with Apple, Health/HealthKit, third-party Health & Fitness apps, and *A Day in the Life of Your Data*. | [Apple Privacy Features](https://www.apple.com/privacy/features/) · [Privacy Controls](https://www.apple.com/privacy/control/) |
| [`App_Store_and_Ecosystem_Security`](App_Store_and_Ecosystem_Security/) | 5 | App Store security and sideloading papers (2021), EU Digital Markets Act (DMA) compliance overview (Mar 2024), 2024 App Store Transparency Report, and *Helping Protect Kids Online* (Feb 2025). | [Apple Developer Security](https://developer.apple.com/security/) · [Apple Legal Transparency](https://www.apple.com/legal/transparency/) |
| [`Security_Certifications`](Security_Certifications/) | 3 | *Security Certifications and Compliance Centre* (Dec 2021) plus 2025 Common Criteria PSD2 Strong Customer Authentication docs for Apple Pay (iOS 18.4 Guidance, macOS 15.4 Security Target). | [Platform Certifications](https://support.apple.com/guide/certifications/welcome/web) · [Apple Pay Certifications](https://support.apple.com/guide/certifications/apple-pay-security-certifications-apc3a0db329f/web) |
| [`Law_Enforcement_and_Transparency`](Law_Enforcement_and_Transparency/) | 4 | US and international Legal Process Guidelines, plus semi-annual Transparency Reports (2024 H2 and 2025 H2). | [Government Info Requests](https://www.apple.com/privacy/government-information-requests/) · [Apple Legal Transparency](https://www.apple.com/legal/transparency/) |
| [`CSAM`](CSAM/) | 8 | 2021 Apple PSI protocol, CSAM detection summaries, and Child Safety threat model review, plus external cryptographic and computer-vision assessments (Bellare, Pinkas, Forsyth). | [Apple Child Safety](https://www.apple.com/child-safety/) |
| [`COVID-19_ContactTracing`](COVID-19_ContactTracing/) | 11 | Joint Apple/Google Exposure Notification specs (Bluetooth, Cryptography, Framework API, FAQ across v1.0–v1.2, 2020) and the ENPA privacy-preserving analytics white paper (Apr 2021). | [Apple Contact Tracing](https://covid19.apple.com/contacttracing/) |

## ⚙️ Automation

- **Daily Apple Platform Security sync** ([`.github/workflows/daily-sync-apple-security-guide.yml`](.github/workflows/daily-sync-apple-security-guide.yml)): checks Apple's live PDF daily at 09:41 UTC, compares its SHA-256 against [`Apple_Platform_Security_Guide/CHECKSUMS.txt`](Apple_Platform_Security_Guide/CHECKSUMS.txt), and commits any new edition along with updated checksums and README counts.
- **README count sync** ([`.github/workflows/sync-readme-pdf-count.yml`](.github/workflows/sync-readme-pdf-count.yml)): runs [`.github/scripts/sync_readme.py`](.github/scripts/sync_readme.py) on pushes to `master` so total and per-collection counts stay in sync with the repository.

## 📝 Notes & Ownership

- This is not an official Apple repository and is not a complete mirror of every Apple publication. Older files reflect Apple's design at the time of publication and may have been superseded.
- Copyright and trademarks belong to Apple Inc. or the respective independent authors. Documents are archived here for reference and research; if you are a rights holder and want a file reviewed or removed, please open an issue.
- Pull requests are welcome for missing historical editions or newly published official English PDFs.
- Credit to [0xmachos](https://github.com/0xmachos) for preserving earlier historical documents.
