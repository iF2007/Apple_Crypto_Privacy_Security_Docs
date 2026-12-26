# 🍎 Apple Cryptography, Privacy, and Security Documents

An unofficial archive of English-edition Apple security, privacy, and cryptography documentation:

- **Archived collections**: currently tracks **119 documents** (**117 PDFs** and **2 Markdown docs**) across **23 collections** — platform security guides, white papers, research papers, formal verification overviews, certifications, compliance/transparency reports, and independent protocol analyses.
- **External technical references**: curated links to engineering deep dives from the [Apple Security Research Blog](https://security.apple.com/blog/) and the [Private Cloud Compute Security Guide](https://security.apple.com/documentation/private-cloud-compute) (web-only references, not included in the archived file count above).

## 📚 Collections

### Core Platform Security, Cryptography & Privacy

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`Apple_Platform_Security_Guide`](Apple_Platform_Security_Guide/) | 11 | <ul><li>Apple Platform Security editions (2019–2026)</li><li>Hardware security, Secure Enclave, and secure boot</li><li>Encryption, OS protections, and Apple service security</li></ul> | [Apple Support](https://support.apple.com/guide/security/welcome/web) · [Latest PDF](https://help.apple.com/pdf/security/en_US/apple-platform-security-guide.pdf) |
| [`CoreCrypto_Formal_Verification`](CoreCrypto_Formal_Verification/) | 2 | <ul><li>Official Apple Markdown technical overview and soundness companion (May 2026, with diagrams)</li><li>Formal verification of <code>corecrypto</code> ML-KEM (FIPS 203) and ML-DSA (FIPS 204) C and ARM64 implementations</li><li>Verification proofs built with SAW, Cryptol, and Isabelle</li></ul> | [Apple Security Research](https://security.apple.com/blog/formal-verification-corecrypto/) · [`apple/corecrypto`](https://github.com/apple/corecrypto/tree/main/corecrypto_verify/technical_overview) |
| [`iMessage_PQ3`](iMessage_PQ3/) | 2 | <ul><li>Independent security analyses of iMessage PQ3 (hybrid ECDH + Kyber/ML-KEM)</li><li>Reductionist proof (Stebila, Univ. of Waterloo)</li><li>Formal Tamarin verification (Basin, Linker, Sasse)</li></ul> | [Apple Security Research](https://security.apple.com/blog/imessage-pq3/) |
| [`Private_Cloud_Compute`](Private_Cloud_Compute/) | 4 | <ul><li>Ernst &amp; Young quarterly rolling 12-month SOC 3 assurance reports</li><li>Covers Apple's Private Cloud Compute Provisioning System (periods ending Oct 2025–Jul 2026)</li></ul> | [PCC Blog](https://security.apple.com/blog/private-cloud-compute/) · [PCC Security Guide](https://security.apple.com/documentation/private-cloud-compute) · [SOC 3 Reports](https://support.apple.com/guide/certifications/apple-private-cloud-compute-soc-3-audit-apc95a31b9d8/web) |
| [`Privacy_White_Papers`](Privacy_White_Papers/) | 11 | <ul><li>Feature privacy papers (2019–2025): Safari, Location Services, Sign in with Apple, Health/HealthKit, and third-party Health &amp; Fitness apps</li><li>Education &amp; ecosystem papers: Schools, <em>A Day in the Life of Your Data</em>, and Apple Privacy Policy (Jul 2025)</li><li>Apple-supported studies on App Tracking Transparency (2022) and cloud data breaches (2022–2023)</li></ul> | [Apple Privacy Features](https://www.apple.com/privacy/features/) · [Privacy Policy](https://www.apple.com/legal/privacy/en-ww/) |

### Applied Cryptography & Privacy-Enhancing Protocols

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`Differential_Privacy`](Differential_Privacy/) | 5 | <ul><li>Apple's Differential Privacy overview</li><li>Apple ML Research papers (2017–2022) on local differential privacy and private federated learning</li><li>Element-level DP and interactive federated statistics with secure aggregation</li></ul> | [Apple Privacy Features](https://www.apple.com/privacy/features/) · [Apple ML Research](https://machinelearning.apple.com/research/learning-with-privacy-at-scale) |
| [`iCloud_Private_Relay`](iCloud_Private_Relay/) | 1 | <ul><li>iCloud Private Relay overview (Dec 2021)</li><li>Dual-hop relay architecture over QUIC/MASQUE</li><li>Oblivious DNS over HTTPS (ODoH) and RSA blind signatures</li></ul> | [Apple Privacy Features](https://www.apple.com/privacy/features/) |
| [`Homomorphic_Encryption`](Homomorphic_Encryption/) | 1 | <ul><li>Apple ML Research's <em>Wally</em> paper (Jul 2026)</li><li>Batched private nearest-neighbor search combining BFV somewhat homomorphic encryption with differential privacy</li></ul> | [Apple ML Research: HE](https://machinelearning.apple.com/research/homomorphic-encryption) · [Wally](https://machinelearning.apple.com/research/wally-search) |
| [`Apple_Reference_Image`](Apple_Reference_Image/) | 1 | <ul><li><em>Apple Reference Image</em> white paper (Sep 2026) on verified photography</li><li>In-sensor ECDSA P-256 signing, Secure Enclave attestation, and RFC 3161 timestamps</li><li>Private Cloud Compute image development and hybrid RSA-3072 + ML-DSA-87 post-quantum signatures</li></ul> | [Apple Security Research](https://security.apple.com/blog/apple-reference-image/) |

### Certifications, Ecosystem Security & Device Privacy

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`Security_Certifications`](Security_Certifications/) | 7 | <ul><li><em>Security Certifications and Compliance Centre</em> (Dec 2021)</li><li>Common Criteria PSD2 Strong Customer Authentication Security Targets and Guidance for Apple Pay</li><li>Covers iOS 18.4 (CCN202510), macOS 15.4 (CCN202511), and visionOS 2.4 (ANSSI202605)</li></ul> | [Platform Certifications](https://support.apple.com/guide/certifications/welcome/web) · [Apple Pay Certifications](https://support.apple.com/guide/certifications/apple-pay-security-certifications-apc3a0db329f/web) |
| [`App_Store_and_Ecosystem_Security`](App_Store_and_Ecosystem_Security/) | 8 | <ul><li>App Store security and sideloading papers (2021)</li><li>App Store Transparency Reports (2022–2024)</li><li>EU DMA security &amp; interoperability papers (2024) and <em>Helping Protect Kids Online</em> (Feb 2025)</li></ul> | [Apple Developer Security](https://developer.apple.com/security/) · [App Store Transparency](https://www.apple.com/legal/app-store/transparency/) |
| [`Personal_Safety_User_Guide`](Personal_Safety_User_Guide/) | 5 | <ul><li>Personal Safety User Guide editions (2022–2026)</li><li>Safety Check and reviewing account, device, and location access</li><li>AirTag unwanted-tracking protection guidance</li></ul> | [Apple Support](https://support.apple.com/guide/personal-safety/welcome/web) · [Latest PDF](https://help.apple.com/pdf/personal-safety/en_US/personal-safety-user-guide.pdf) |
| [`Vision_Pro_Privacy`](Vision_Pro_Privacy/) | 1 | <ul><li>Apple Vision Pro Privacy Overview (Feb 2024)</li><li>Optic ID, eye-input isolation, and surroundings data</li><li>Persona, EyeSight, and Guest User protections</li></ul> | [Apple Privacy](https://www.apple.com/privacy/) |
| [`Audio_Intelligence_Privacy`](Audio_Intelligence_Privacy/) | 2 | <ul><li>Audio Intelligence Privacy Overview editions (Sep &amp; Dec 2026) for Apple Watch (S11 chip and Secure Exclave) and paired iPhone</li><li>Covers Siri Recap, Live Rewind, Shazam, and Sound Recognition</li></ul> | [Apple Privacy Features](https://www.apple.com/privacy/features/) · [Secure Exclaves Blog](https://security.apple.com/blog/secure-exclaves/) |

### Regulatory Compliance & Transparency

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`EU_DMA_and_DSA_Compliance`](EU_DMA_and_DSA_Compliance/) | 10 | <ul><li>EU Digital Markets Act (DMA) non-confidential compliance reports (2024–2026)</li><li>Android interoperability consultation response (May 2026) and Platform Interoperability Report (Sep 2026)</li><li>EU Digital Services Act (DSA) App Store annual risk assessments (2023–2026)</li></ul> | [Apple Legal: DMA](https://www.apple.com/legal/dma/) · [Apple Legal: DSA](https://www.apple.com/legal/dsa/) |
| [`Law_Enforcement_and_Transparency`](Law_Enforcement_and_Transparency/) | 6 | <ul><li>US and international Legal Process Guidelines</li><li>Semi-annual Transparency Reports (2024 H1–2025 H2)</li></ul> | [Government Info Requests](https://www.apple.com/privacy/government-information-requests/) · [Apple Legal Transparency](https://www.apple.com/legal/transparency/) |

### Specialized & Historical Protocols

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`CSAM`](CSAM/) | 8 | <ul><li>2021 Apple PSI protocol, CSAM detection summaries, and Child Safety threat model review</li><li>External cryptographic and computer-vision assessments (Bellare, Pinkas, Forsyth)</li></ul> | [Apple Child Safety](https://www.apple.com/child-safety/) |
| [`COVID-19_ContactTracing`](COVID-19_ContactTracing/) | 11 | <ul><li>Joint Apple/Google Exposure Notification specs across v1.0–v1.2 (2020): Bluetooth, Cryptography, Framework API, and FAQ</li><li>ENPA privacy-preserving analytics white paper (Apr 2021)</li></ul> | [Apple Contact Tracing](https://covid19.apple.com/contacttracing/) |
| [`FairPlay_Streaming`](FairPlay_Streaming/) | 1 | <ul><li>FairPlay Streaming overview (Sep 2016)</li><li>AES-128 content-key delivery and RSA/AES/KDF key wrapping</li><li>SPC/CKC anti-replay and AirPlay key request protocol</li></ul> | [Apple Developer](https://developer.apple.com/streaming/fps/) |

### Superseded Platform Archives

| Collection | Docs | What it covers | Source |
| :--- | :---: | :--- | :--- |
| [`iOS`](iOS/) | 13 | <ul><li>Archived iOS Security guides (2012–2019)</li><li>2018 iOS Security Overview for IT (published before Apple folded them into Platform Security)</li></ul> | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |
| [`macOS`](macOS/) | 6 | <ul><li>Historical Mac security docs (2008–2018): Mac OS X 10.5/10.6 configuration guides and OS X 10.9/10.11 core technologies</li><li>macOS Security Overview for IT and Apple T2 Security Chip overview</li></ul> | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |
| [`Enterprise_Security`](Enterprise_Security/) | 1 | <ul><li><em>Apple at Work — Platform Security</em> overview (Nov 2019)</li><li>Cross-platform enterprise security summary for iOS, iPadOS, and macOS (Data Protection, FileVault, Notarization, VPN, Cisco Security Connector)</li></ul> | [Apple at Work](https://www.apple.com/business/) · [Enterprise IT](https://www.apple.com/business/it/) |
| [`FaceID`](FaceID/) | 2 | <ul><li>Early Face ID Security guides (Sep &amp; Nov 2017) for iPhone X</li><li>TrueDepth camera, attention detection, and Secure Enclave protection</li></ul> | Superseded by [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) |

## 🔬 Apple Security Research (External Links)

Curated technical engineering posts from the [Apple Security Research Blog](https://security.apple.com/blog/) (excluding bounty and research-device program announcements) plus the online PCC Security Guide:

### Cryptography & Formal Verification

- [A blueprint for formal verification of Apple corecrypto](https://security.apple.com/blog/formal-verification-corecrypto/) *(May 2026)* — Formal verification (SAW, Cryptol, Isabelle) of `corecrypto` ML-KEM (FIPS 203) and ML-DSA (FIPS 204) C/ARM64 implementations; archived Markdown overview and soundness companion in [`CoreCrypto_Formal_Verification/`](CoreCrypto_Formal_Verification/).
- [iMessage with PQ3: The new state of the art in quantum-secure messaging at scale](https://security.apple.com/blog/imessage-pq3/) *(Feb 2024)* — Hybrid ECDH + ML-KEM-1024 messaging protocol with ongoing post-quantum rekeying; independent formal and reductionist proofs in [`iMessage_PQ3/`](iMessage_PQ3/).
- [Advancing iMessage security: iMessage Contact Key Verification](https://security.apple.com/blog/imessage-contact-key-verification/) *(Oct 2023)* — Key Transparency (KT) architecture using a verifiable log-backed map for cryptographic inclusion proofs and consistency auditing against key-directory compromise.
- [Apple Reference Image: A New Approach for Verified Photography](https://security.apple.com/blog/apple-reference-image/) *(Sep 2026)* — In-sensor ECDSA P-256 signing, Secure Enclave attestation, OHTTP RFC 3161 timestamps, PCC development, and composite RSA-3072 + ML-DSA-87 post-quantum signatures; companion white paper in [`Apple_Reference_Image/`](Apple_Reference_Image/).

### Private Cloud Compute (PCC)

- [Private Cloud Compute: A new frontier for AI privacy in the cloud](https://security.apple.com/blog/private-cloud-compute/) *(Jun 2024)* — Foundational architecture for stateless, cryptographically attested, non-targetable, and verifiable cloud AI inference on custom Apple silicon; SOC 3 assurance reports in [`Private_Cloud_Compute/`](Private_Cloud_Compute/).
- [Security research on Private Cloud Compute](https://security.apple.com/blog/pcc-security-research/) *(Oct 2024)* — Introduces the [PCC Security Guide](https://security.apple.com/documentation/private-cloud-compute), public source code/binaries for key components, and the Virtual Research Environment (VRE) on Apple silicon Macs.
- [Expanding Private Cloud Compute](https://security.apple.com/blog/expanding-pcc/) *(Jun 2026)* — Extends PCC privacy and verifiability guarantees to third-party data centers (Google Cloud with NVIDIA Confidential Computing, Intel TDX, and Google Titan).

### Silicon, OS Isolation & Memory Safety

- [Secure Exclaves and Ambient Sensing](https://security.apple.com/blog/secure-exclaves/) *(Nov 2026)* — Hardware-isolated L4 microkernel runtime (`exclaveOS`), SPTM page-type memory isolation, isolated Apple Neural Engine queues, Swift Secure IPC, and incremental Isabelle/HOL + AutoCorres2 formal verification; complements [`Audio_Intelligence_Privacy/`](Audio_Intelligence_Privacy/).
- [Memory Integrity Enforcement: A complete vision for memory safety in Apple devices](https://security.apple.com/blog/memory-integrity-enforcement/) *(Sep 2025)* — Always-on hardware and OS memory safety combining synchronous Enhanced Memory Tagging Extension (EMTE), secure typed allocators, and Tag Confidentiality Enforcement across the kernel and 70+ userland processes.
- [Towards the next generation of XNU memory safety: kalloc_type](https://security.apple.com/blog/towards-the-next-generation-of-xnu-memory-safety/) *(Oct 2022)* — Type-isolated XNU kernel heap allocator design and security evaluation for mitigating temporal memory-safety (use-after-free) exploitation.
- [What if we had the SockPuppet vulnerability in iOS 16?](https://security.apple.com/blog/what-if-we-had-sockpuppet-in-ios16/) *(May 2023)* — Empirical exploitability analysis testing `kalloc_type` in iOS 16 against the real-world SockPuppet XNU use-after-free vulnerability.

## ⚙️ Automation

- **Daily Apple Platform Security sync** ([`.github/workflows/daily-sync-apple-security-guide.yml`](.github/workflows/daily-sync-apple-security-guide.yml)):
  - Checks Apple's live PDF daily at 09:41 UTC and compares its SHA-256 against [`Apple_Platform_Security_Guide/CHECKSUMS.txt`](Apple_Platform_Security_Guide/CHECKSUMS.txt).
  - Verifies checksums and commits any new edition along with updated README counts.
- **README count sync & PR validation** ([`.github/workflows/sync-readme-pdf-count.yml`](.github/workflows/sync-readme-pdf-count.yml)):
  - Validates [`README.md`](README.md) counts, PDF headers, and `CHECKSUMS.txt` integrity on pull requests to `master`.
  - Auto-syncs counts via [`.github/scripts/sync_readme.py`](.github/scripts/sync_readme.py) on pushes to `master`.

## 📝 Notes & Ownership

- This is not an official Apple repository and is not a complete mirror of every Apple publication. Older files reflect Apple's design at the time of publication and may have been superseded.
- Copyright and trademarks belong to Apple Inc. or the respective independent authors. Documents are archived here for reference and research; if you are a rights holder and want a file reviewed or removed, please open an issue.
- Pull requests are welcome for missing historical editions, newly published official English documentation, or notable external technical references.
- Credit to [0xmachos](https://github.com/0xmachos) for preserving earlier historical documents.
