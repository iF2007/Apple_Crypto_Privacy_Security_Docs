<!-- Copyright (c) (2026) Apple Inc. All rights reserved.

 corecrypto is licensed under Apple Inc.’s Internal Use License Agreement (which
 is contained in the License.txt file distributed with corecrypto) and only to
 people who accept that license. IMPORTANT:  Any license rights granted to you by
 Apple Inc. (if any) are limited to internal use within your organization only on
 devices and computers you own or control, for the sole purpose of verifying the
 security characteristics and correct functioning of the Apple Software.  You may
 not, directly or indirectly, redistribute the Apple Software or any portions thereof.
-->

# Verification Details

No formal verification project can provide an absolute guarantee of correctness or security. The following notes seek to clarify subtleties and limitations of particular corecrypto verification projects, especially regarding what we do and do not prove.

## Spring 2026 — ML-KEM and ML-DSA Functional Correctness

### Tools

Our functional correctness results depend on tools including Isabelle, AutoCorres2, SAW, Cryptol, Apple Clang, cryptol-to-isabelle, and their dependencies.

* [Isabelle](https://isabelle.in.tum.de), is an interactive theorem prover which supports multiple logics. We primarily use the “Isabelle/HOL” instantiation of “higher-order logic”.

* [AutoCorres2](https://www.isa-afp.org/entries/AutoCorres2.html), is a tool to facilitate the verification of C programs within Isabelle.

* [SAW](https://tools.galois.com/saw) (Software Analysis Workbench), is a tool that provides the ability to formally verify properties of code written in languages including C, using bounded model-checking based on SAT and SMT solvers, and a proof scripting language.

* [Cryptol](https://tools.galois.com/cryptol), is a mathematically focused programming language for creating, analyzing, and verifying complex cryptographic algorithms.

* Apple Clang, distributed via [Xcode](https://developer.apple.com/xcode) and the [Command Line Tools for Xcode](https://developer.apple.com/documentation/xcode/command-line-tools), is a C language family compiler based on Clang and LLVM.

* cryptol-to-isabelle is a tool that automates translating a subset of Cryptol into Isabelle.

### Specification notes

* We prove functional correctness results for corecrypto’s implementations of both ML-KEM and ML-DSA, but we do not attempt to formally verify other properties such as side-channel resistance. We extensively address resistance to side channels via other means, including specialized reviews, hardware features such as Data Independent Timing (DIT), and simulation testing in our engineering process.

* Our Isabelle translations of the parts of FIPS 203 and FIPS 204 that we implement serve as our specifications of functional correctness and must themselves be correct. We have carefully reviewed the resulting Isabelle FIPS specifications internally, and we have hired a third-party firm with expertise in formally verifying cryptography to audit them.

* The FIPS 204 specification of ML-DSA.Sign and our theorems both require that valid secret keys are provided. We design corecrypto APIs with this constraint in mind.

* Our top-level functional correctness theorems demonstrate that our C entry-points return success or indicate errors correctly on the inputs we check and that correct output values are returned on success. Therefore, corecrypto clients must only use output values from these entry-points when corecrypto returns `CCERR_OK`.

* Beyond computing correct outputs, there are additional security requirements, such as “destruction of intermediate values”, that our proofs do not fully cover and that we address conventionally.

### Coverage notes

We have several routines for which our SAW analysis has limitations and that we further conventionally assure. Specifically:

1. Our top-level ML-DSA SAW verification scripts by default only check our composed implementations of ML-DSA.Sign and ML-DSA.Verify on messages and configurations of specific sizes. Our per-subroutine results — for example, for `cckeccak`-family functions — are often more complete.

2. We assume specifications for our memory management primitives and for low-level routines that we treat as intrinsics.

3. We treat our random number generator `ccrng_generate` as an uninterpreted function. The resulting proofs hold for arbitrary outputs, but entropy quality is assured conventionally, not with SAW.

4. We use a SAW feature called cutpoints to help verify our sampling function implementations for ML-KEM and ML-DSA and to help verify signing and verification operations — but our use of this feature in these contexts relies on manual termination arguments.

### Tool interoperability and soundness notes

SAW contracts vs. Cryptol models
: To reason about our implementation, we mechanically translate details that can be expressed in Cryptol, such as functional specifications, to Isabelle via `cryptol-to-isabelle` for comparison there to our translated FIPS specifications. However, some important details such as heap preconditions cannot be fully expressed in Cryptol. We encode these details in our SAW contracts and manually validate them. And when necessary, such as for functional preconditions, we further manually translate them to Isabelle, where we hand-validate them again. In both cases, we manually ensure that these manually maintained details stay in sync as code evolves.

SAW usage
: We use SAW to check our C subroutines in particular ways. However, for multiple reasons, it is possible that undefined behavior exists in our C subroutines that our uses of SAW cannot catch. For example, for interoperability reasons, the C subroutine compilations that we check with SAW differ from the compilations we use in production, in part by being compiled with different compiler flags. Therefore, we complement SAW’s SMT-based bounded model-checking with conventional practices such as code review, fuzzing, sanitizers, and other bounds-safety technology, particularly to help better detect undefined behavior that our uses of SAW may miss.

Tool soundness
: The assurance and security benefits produced by our results depend on the soundness and behavior of several tools, including Isabelle, SAW, SAW’s SMT solvers, the cryptol-to-isabelle translator, and Apple Clang. Overall, we reduce our exposure to problems in these tools by limiting our use of advanced features of SAW, translating a limited subset of the full Cryptol language, producing manual termination arguments, cross-checking in certain cases with multiple SMT solvers or solver configurations, using the conventional assurance practices mentioned previously, and checking that Apple Clang and AutoCorres2 agree about the meaning of the C code that both process.

ARM64 model
: We formalize only the small subset of the ARM64 ISA that we need with the goal of avoiding complex architectural features like page tables and the full ARMv8 memory model. We have also carefully reviewed the resulting model.
