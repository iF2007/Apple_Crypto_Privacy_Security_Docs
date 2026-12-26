# 🍎 Apple Cryptography, Privacy, and Security Documents

An unofficial archive of English-edition Apple security, privacy, and cryptography documentation: platform security guides, white papers, research papers, formal verification overviews, compliance and transparency reports, and independent protocol analyses.

Currently tracks **119 documents** (**117 PDFs** and **2 Markdown docs**) across **23 collections**.

## 📚 Collections

### Core Platform Security, Cryptography & Privacy

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`Apple_Platform_Security_Guide`](Apple_Platform_Security_Guide/) | 11 | Apple Platform Security editions (2019–2026): hardware security, Secure Enclave, secure boot, encryption, and OS/service protections. | [Apple Support](https://support.apple.com/guide/security/welcome/web) · [Latest PDF](https://help.apple.com/pdf/security/en_US/apple-platform-security-guide.pdf) |
| [`CoreCrypto_Formal_Verification`](CoreCrypto_Formal_Verification/) | 2 | Official Apple Markdown technical overview and soundness companion (May 2026, with diagrams) on formally verifying `corecrypto` ML-KEM (FIPS 203) and ML-DSA (FIPS 204) C and ARM64 implementations using SAW, Cryptol, and Isabelle. | [Apple Security Research](https://security.apple.com/blog/formal-verification-corecrypto/) · [`apple/corecrypto`](https://github.com/apple/corecrypto/tree/main/corecrypto_verify/technical_overview) |
| [`iMessage_PQ3`](iMessage_PQ3/) | 2 | Independent security analyses of iMessage PQ3 (hybrid ECDH + Kyber/ML-KEM): reductionist proof (Stebila, Univ. of Waterloo) and formal Tamarin verification (Basin, Linker, Sasse). | [Apple Security Research](https://security.apple.com/blog/imessage-pq3/) |
| [`Private_Cloud_Compute`](Private_Cloud_Compute/) | 4 | Ernst & Young quarterly rolling 12-month SOC 3 assurance reports on Apple's Private Cloud Compute Provisioning System (periods ending Oct 2025–Jul 2026). | [Apple Security Research](https://security.apple.com/blog/private-cloud-compute/) · [SOC 3 Reports](https://support.apple.com/guide/certifications/apple-private-cloud-compute-soc-3-audit-apc95a31b9d8/web) |
| [`Privacy_White_Papers`](Privacy_White_Papers/) | 11 | Feature, education, and ecosystem privacy papers (2019–2025): Safari, Location Services, Sign in with Apple, Health/HealthKit and third-party Health & Fitness apps, Schools, *A Day in the Life of Your Data*, Apple Privacy Policy (Jul 2025), plus Apple-supported studies on App Tracking Transparency (2022) and cloud data breaches (2022–2023). | [Apple Privacy Features](https://www.apple.com/privacy/features/) · [Privacy Policy](https://www.apple.com/legal/privacy/en-ww/) |

### Applied Cryptography & Privacy-Enhancing Protocols

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`Differential_Privacy`](Differential_Privacy/) | 5 | Apple's overview plus Apple ML Research papers (2017–2022) on local differential privacy, private federated learning, element-level DP, and interactive federated statistics with secure aggregation. | [Apple Privacy Features](https://www.apple.com/privacy/features/) · [Apple ML Research](https://machinelearning.apple.com/research/learning-with-privacy-at-scale) |
| [`iCloud_Private_Relay`](iCloud_Private_Relay/) | 1 | iCloud Private Relay overview (Dec 2021): dual-hop relay design, QUIC/MASQUE, Oblivious DNS over HTTPS (ODoH), and RSA blind signatures. | [Apple Privacy Features](https://www.apple.com/privacy/features/) |
| [`Homomorphic_Encryption`](Homomorphic_Encryption/) | 1 | Apple ML Research's *Wally* paper (Jul 2026) on batched private nearest-neighbor search combining BFV somewhat homomorphic encryption with differential privacy. | [Apple ML Research: HE](https://machinelearning.apple.com/research/homomorphic-encryption) · [Wally](https://machinelearning.apple.com/research/wally-search) |
| [`Apple_Reference_Image`](Apple_Reference_Image/) | 1 | *Apple Reference Image* white paper (Sep 2026) on verified photography: in-sensor ECDSA P-256 signing, Secure Enclave attestation, RFC 3161 timestamps, Private Cloud Compute image development, and hybrid RSA-3072 + ML-DSA-87 post-quantum signatures. | [Apple Security Research](https://security.apple.com/blog/apple-reference-image/) |

### Certifications, Ecosystem Security & Device Privacy

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`Security_Certifications`](Security_Certifications/) | 7 | *Security Certifications and Compliance Centre* (Dec 2021) plus Common Criteria PSD2 Strong Customer Authentication Security Targets and Guidance for Apple Pay on iOS 18.4 (CCN202510), macOS 15.4 (CCN202511), and visionOS 2.4 (ANSSI202605). | [Platform Certifications](https://support.apple.com/guide/certifications/welcome/web) · [Apple Pay Certifications](https://support.apple.com/guide/certifications/apple-pay-security-certifications-apc3a0db329f/web) |
| [`App_Store_and_Ecosystem_Security`](App_Store_and_Ecosystem_Security/) | 8 | App Store security and sideloading papers (2021), App Store Transparency Reports (2022–2024), EU DMA security and interoperability papers (2024), and *Helping Protect Kids Online* (Feb 2025). | [Apple Developer Security](https://developer.apple.com/security/) · [App Store Transparency](https://www.apple.com/legal/app-store/transparency/) |
| [`Personal_Safety_User_Guide`](Personal_Safety_User_Guide/) | 5 | Personal Safety User Guide editions (2022–2026): Safety Check, reviewing account/device/location access, and AirTag unwanted-tracking guidance. | [Apple Support](https://support.apple.com/guide/personal-safety/welcome/web) · [Latest PDF](https://help.apple.com/pdf/personal-safety/en_US/personal-safety-user-guide.pdf) |
| [`Vision_Pro_Privacy`](Vision_Pro_Privacy/) | 1 | Apple Vision Pro Privacy Overview (Feb 2024): Optic ID, eye-input isolation, surroundings data, Persona, EyeSight, and Guest User. | [Apple Privacy](https://www.apple.com/privacy/) |
| [`Audio_Intelligence_Privacy`](Audio_Intelligence_Privacy/) | 2 | Audio Intelligence Privacy Overview editions (Sep & Dec 2026) for Apple Watch (S11 chip and Secure Exclave) and paired iPhone: Siri Recap, Live Rewind, Shazam, and Sound Recognition. | [Apple Privacy Features](https://www.apple.com/privacy/features/) |

### Regulatory Compliance & Transparency

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`EU_DMA_and_DSA_Compliance`](EU_DMA_and_DSA_Compliance/) | 10 | EU Digital Markets Act (DMA) non-confidential compliance reports (2024–2026), Android interoperability consultation response (May 2026), Platform Interoperability Report (Sep 2026), and EU Digital Services Act (DSA) App Store annual risk assessments (2023–2026). | [Apple Legal: DMA](https://www.apple.com/legal/dma/) · [Apple Legal: DSA](https://www.apple.com/legal/dsa/) |
| [`Law_Enforcement_and_Transparency`](Law_Enforcement_and_Transparency/) | 6 | US and international Legal Process Guidelines, plus semi-annual Transparency Reports (2024 H1–2025 H2). | [Government Info Requests](https://www.apple.com/privacy/government-information-requests/) · [Apple Legal Transparency](https://www.apple.com/legal/transparency/) |

### Specialized & Historical Protocols

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`CSAM`](CSAM/) | 8 | 2021 Apple PSI protocol, CSAM detection summaries, and Child Safety threat model review, plus external cryptographic and computer-vision assessments (Bellare, Pinkas, Forsyth). | [Apple Child Safety](https://www.apple.com/child-safety/) |
| [`COVID-19_ContactTracing`](COVID-19_ContactTracing/) | 11 | Joint Apple/Google Exposure Notification specs (Bluetooth, Cryptography, Framework API, FAQ across v1.0–v1.2, 2020) and the ENPA privacy-preserving analytics white paper (Apr 2021). | [Apple Contact Tracing](https://covid19.apple.com/contacttracing/) |
| [`FairPlay_Streaming`](FairPlay_Streaming/) | 1 | FairPlay Streaming overview (Sep 2016): AES-128 content-key delivery, RSA/AES/KDF key wrapping, SPC/CKC anti-replay, and AirPlay key request protocol. | [Apple Developer](https://developer.apple.com/streaming/fps/) |

### Superseded Platform Archives

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`iOS`](iOS/) | 13 | Archived iOS Security guides (2012–2019) and the 2018 iOS Security Overview for IT, published before Apple folded them into Platform Security. | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |
| [`macOS`](macOS/) | 6 | Historical Mac security docs (2008–2018): Mac OS X 10.5/10.6 configuration guides, OS X 10.9/10.11 core technologies, macOS Security Overview for IT, and Apple T2 Security Chip overview. | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |
| [`Enterprise_Security`](Enterprise_Security/) | 1 | *Apple at Work — Platform Security* overview (Nov 2019): cross-platform enterprise security summary for iOS, iPadOS, and macOS (Data Protection, FileVault, Notarization, VPN, Cisco Security Connector). | [Apple at Work](https://www.apple.com/business/) · [Enterprise IT](https://www.apple.com/business/it/) |
| [`FaceID`](FaceID/) | 2 | Early Face ID Security guides (Sep & Nov 2017) for iPhone X: TrueDepth camera, attention detection, and Secure Enclave protection. | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |

## ⚙️ Automation

- **Daily Apple Platform Security sync** ([`.github/workflows/daily-sync-apple-security-guide.yml`](.github/workflows/daily-sync-apple-security-guide.yml)): checks Apple's live PDF daily at 09:41 UTC, compares its SHA-256 against [`Apple_Platform_Security_Guide/CHECKSUMS.txt`](Apple_Platform_Security_Guide/CHECKSUMS.txt), verifies checksums, and commits any new edition along with updated README counts.
- **README count sync & PR validation** ([`.github/workflows/sync-readme-pdf-count.yml`](.github/workflows/sync-readme-pdf-count.yml)): validates [`README.md`](README.md) counts, PDF headers, and `CHECKSUMS.txt` integrity on pull requests to `master`, and auto-syncs counts via [`.github/scripts/sync_readme.py`](.github/scripts/sync_readme.py) on pushes to `master`.

## 📝 Notes & Ownership

- This is not an official Apple repository and is not a complete mirror of every Apple publication. Older files reflect Apple's design at the time of publication and may have been superseded.
- Copyright and trademarks belong to Apple Inc. or the respective independent authors. Documents are archived here for reference and research; if you are a rights holder and want a file reviewed or removed, please open an issue.
- Pull requests are welcome for missing historical editions or newly published official English documentation.
- Credit to [0xmachos](https://github.com/0xmachos) for preserving earlier historical documents.
