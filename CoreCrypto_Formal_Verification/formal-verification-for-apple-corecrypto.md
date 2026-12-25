<!-- Copyright (c) (2026) Apple Inc. All rights reserved.

 corecrypto is licensed under Apple Inc.’s Internal Use License Agreement (which
 is contained in the License.txt file distributed with corecrypto) and only to
 people who accept that license. IMPORTANT:  Any license rights granted to you by
 Apple Inc. (if any) are limited to internal use within your organization only on
 devices and computers you own or control, for the sole purpose of verifying the
 security characteristics and correct functioning of the Apple Software.  You may
 not, directly or indirectly, redistribute the Apple Software or any portions thereof.
-->

# Formal verification for Apple corecrypto: ML-KEM and ML-DSA in 2026

corecrypto provides the cryptographic implementation used across Apple devices. To protect against threats posed by future quantum computers, we have carefully implemented the ML-KEM and ML-DSA post-quantum algorithms in corecrypto following their defining standards, FIPS 203 and FIPS 204. And to detect a range of possible implementation mistakes, we have combined formal verification with strong conventional assurance practices including thorough testing, code review, and fuzzing to help assure specific properties of these new implementations.

Formal verification uses mathematical proofs to demonstrate that an object satisfies specific properties that we define. Because it can be difficult to do at scale, formal verification has generally been attempted for hardware and software only where the stakes are extraordinary.

An important milestone in formal verification for cryptography occurred in the mid 2010’s when researchers used formal methods to analyze the TLS 1.3 protocol and several of its implementations, after earlier TLS protocol versions and implementations suffered a series of high-profile vulnerabilities. Today cryptography is an excellent candidate for verification, not only because the consequences of a failed implementation are undeniably high, but also because vetted specifications for the mathematical algorithms used in cryptographic implementations are more readily available to verify against.

Functional correctness is the most important kind of property to formally assure because correctness bugs — for example, logic bugs that cause an implementation to return incorrect outputs — are among the easiest and most powerful bugs to attack beyond pure memory safety bugs. That’s why, in this technical overview, we describe in detail how we prove under reasonable assumptions that corecrypto's new quantum-secure implementations of ML-KEM and ML-DSA behave correctly on a much wider range of inputs than we can feasibly test with conventional methods, while simultaneously assuring other necessary properties by conventional means.

In this document, we cover:

* Our formal verification process for corecrypto — our priorities, requirements, tool choices, and overall method
* The detailed approach we used to write our proofs, with two running examples
* Our evaluation of what our proofs achieve and their limitations

And in its companion [`soundness.md`](./soundness.md) we go into more detail about:

* Our assumptions and the remaining limitations

Together, these documents elaborate on the technical details of our approach as introduced in [A blueprint for formal verification of Apple corecrypto](https://security.apple.com/blog/formal-verification-corecrypto).

## **Process overview**

We designed a custom verification approach for our ML-KEM and ML-DSA implementations. Before doing so, we thoroughly evaluated whether to build on a range of prior work. Some prior implementations and tools that we considered include Libjade, Libcrux, mlkem-native and mldsa-native, Fiat-Crypto, and VALE. Each of these projects represents valuable, rigorous work, and we gave each of them serious consideration. However, none fully met our requirements. That’s why, inspired by our analysis of these parallel efforts, we designed a customized approach based on these dimensions, which we aimed to better support:

1. **A mix of languages:** A combination of portable C and CPU instructions (ARM64 assembly), which provides precise control of the processor using tools and toolchains that we already deeply support.
2. **Compatible with our developer tools**: To take advantage of the processor capabilities they support and the optimization and security hardening already built into them, such as pointer authentication codes.
3. **Advanced mathematics:** Formulas we use for performance optimizations and to minimize signals observable by adversaries, beyond reference implementations.
4. **Rapid evolution:** The need to preserve the formal verification of our implementation, while we continue to improve performance and security in fast development cycles.

The approach we designed for this project combines two existing verification tools:

* **Isabelle,** an open-source interactive theorem prover, which we already use as part of verifying the hardware Public Key Accelerator (PKA), part of the [Secure Enclave](https://support.apple.com/guide/security/the-secure-enclave-sec59b0b31ff/web).
* **SAW** (Software Analysis Workbench), an open-source tool developed by Galois to formally verify properties of software programs on large swathes of inputs against specifications written in a domain-specific language called Cryptol, using SAT and SMT solvers and a simple proof scripting language.

Each of these tools solves a distinct part of our requirements, and we added or extended additional tools to fill the remaining gaps:

* **`cryptol-to-isabelle`**, a translator created by Galois to our specifications. We use it to bridge from SAW to Isabelle to formally compare C subroutines to Isabelle specifications.
* [**AutoCorres2**](https://www.isa-afp.org/entries/AutoCorres2.html), an Isabelle extension for C verification, which we use to convert our verified C subroutines into more detailed specifications, and against which we verify our optimized and hardened ARM64 subroutines.
* **`refine_arm64`**, a new Isabelle command, which we combine with additional new Isabelle libraries to ease proving the many theorems that are required to show that our hardened ARM64 replacement subroutines are equivalent to the AutoCorres2 translations of the verified C subroutines that they are intended to replace.
* Our **new Isabelle libraries**, which specifically include:
    * A model of the behavior of the ARM64 instructions we use.
    * A formalization of the “refinement calculus” on which our work is based.
    * A new separation algebra library with improved proof automation.

These new tools greatly help us to automate the process of proving theorems about the behavior of both our C and ARM64 subroutines.

The resulting process flow is depicted below at a high level. In it, we begin by first formally specifying ML-KEM and ML-DSA as standardized by NIST in Isabelle, and continue by building up many smaller theorems about our optimized C and ARM64 implementation, which ultimately set us up to finally prove that our C code and ARM64 subroutines compute correct results as defined by our formalizations of the relevant NIST standards on the inputs that we check, and under the assumptions that we make.

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="flow-dark.png">
  <img alt="" src="flow.png" width="750">
</picture>
</div>

To help guide independent review of our complete results, this document provides a deeper dive into our formal methods.

## Our approach

FIPS 203 and FIPS 204 define their main algorithms — such as for key generation, encapsulation, decapsulation, signing, and signature verification — in terms of smaller numbered algorithms such as “Algorithm 9: NTT(f).” We think of these smaller algorithms as subroutines, and we subdivide our functional correctness proofs to align with them.

For each of our C entry points, which correspond to FIPS main algorithms, we prove top-to-bottom functional correctness results by composing results proven for subroutines, following a common basic approach. And for the subroutines that we replace with optimized ARM64 instructions, we use an extended approach that builds upon our basic approach.

Three practical benefits follow from this combined approach: we get to parallelize and speed up our verification process across entry points and subroutines, the division eases proof maintenance by streamlining our proofs, and proving the theorems that we require is easier because it’s usually easier to prove two small theorems, rather than one big one.

### Verifying C

Our goal is to show that our C entry points correctly implement their corresponding FIPS algorithms — one subroutine at a time — which we pursue in five steps per subroutine, plus one more for entry points:

1. **Formalize each definition required** **in Isabelle**. Line by line, we meticulously translate each FIPS algorithm that we use, and any supporting definitions required, into Isabelle specifications. We carefully review these translations — followed by an audit from a third-party firm with expertise in formally verifying cryptography — because our results depend on them being correct.
2. **Model our C implementation in Cryptol**. Cryptol is a domain-specific language for modeling cryptographic algorithms. We use it to model our C implementation while abstracting away many low-level C details, such as stack and heap layout, detailed control flow, and memory aliasing. This leaves room to optimize our C implementation while simultaneously making strong commitments about its functional behavior. With further work, these commitments allow us to prove that the C we have written correctly implements its Isabelle specification.
3. **Use SAW to prove that our C code matches its Cryptol models**. With some assumptions, we use SAW to check that a compilation of our C code computes the same function as its Cryptol model. We establish this result in SAW via bounded model checking with SMT solvers, plus simple arguments in SAW’s proof-scripting language at each of the specific parameter assignments required by the ML-KEM and ML-DSA sizes that we support, with one limitation[^1] for ML-DSA.
4. **Translate our Cryptol models to Isabelle**. We use the `cryptol-to-isabelle` translator, which we worked with Galois to build, to machine translate our Cryptol models into Isabelle, so we can formally compare them with our separately written Isabelle FIPS specifications.
5. **Prove in Isabelle that each Cryptol model *refines* its corresponding specification**. “Refine,” meaning to prove that the Isabelle functions that represent our Cryptol models and the Isabelle functions that represent their specifications jointly transform related inputs to related outputs. Specific input and output relations used in these results then define how concrete data types, such as signed words in C, correspond to abstract FIPS data types, such as integers in Z<sub>q</sub> — as well as the precise inputs to which the resulting theorem applies.
6. **Compose refinement results to achieve practical assurance**. After we prove refinement theorems for all required subroutines, there’s one more step for entry points: to check that our composed results apply to all required inputs.

Together these steps verify our **main result**: that each relevant C entry point **computes the correct results** with regard to the Isabelle FIPS specification of its corresponding main algorithm, on all the inputs covered by our bounded model-checking and our refinement theorems.

[^1]: **ML-DSA limitation: We presently verify ML-DSA on all messages of the sizes that we pick, but not all messages of all sizes. We verify other parts of our implementation, for example* *including our Keccak permutation, on all inputs up to our other assumptions.*

#### An example: verifying  NTT(f)

In the context of ML-KEM, NTT(f) is the Number Theoretic Transform and is specified as FIPS 203 Algorithm 9. Let’s look at an example to see how this approach helps verify that our optimized implementation of NTT(f) refines the ML-KEM NTT(f) algorithm specified by FIPS 203.

NTT(f) exists in FIPS 203 to convert data processed by ML-KEM — 256-element arrays of polynomial coefficients — into an alternate representation that can be efficiently multiplied. It’s a particularly good example of a subroutine that we want to deeply optimize and then prove correct piece by piece.

Our C implementation of NTT(f) is called `ccmlkem_ntt_forward` and consists of a fixed outermost loop:

```c
1: void ccmlkem_ntt_forward(int16_t coeffs[256])
2: {
3:     for (unsigned l = 7; l >= 1; l -= 1) {
4:         ccmlkem_ntt_forward_layer(coeffs, l);
5:     }
6: }
```

This loop calls a subroutine — `ccmlkem_ntt_forward_layer`, shown next — that implements additional inner loops that we want to optimize.

`ccmlkem_ntt_forward_layer` contains three optimizations that we want to verify, the third of which is substantial:

```c
 1: void ccmlkem_ntt_forward_layer(int16_t coeffs[256], unsigned layer)
 2: {
 3:      unsigned len = 1 << layer;
 4:      unsigned i = 128 >> layer;
 5:
 6:      for (unsigned start = 0; start < 256; start += 2 * len) {
 7:         uint32_t zeta = ccmlkem_zetas[i++];
 8:
 9:         for (unsigned j = start; j < start + len; j++) {
10:             int16_t t = ccmlkem_mult_partial(zeta, coeffs[j + len]);
11:             coeffs[j + len] = coeffs[j] - t;
12:             coeffs[j] += t;
13:         }
14:     }
15: }
```

First, `len` is computed here by left-shifting rather than by division as specified in FIPS 203. Second, `zeta` is precomputed and looked up at runtime in a table, rather than computed by exponentiation. And finally, posing the greatest challenge to verify: `ccmlkem_ntt_forward_layer`’s innermost loop body computes its updates via `ccmlkem_mult_partial`, which uses an alternate multiplication algorithm called Plantard multiplication. Plantard multiplication operates on a data representation, based on *signed* 16-bit integers centered on 0, that removes the need for some expensive, interleaved modular reductions that FIPS 203 specifies — a valuable optimization inside a triply nested loop.

All of these optimizations are valid, but the correctness of the Plantard arithmetic optimization is much more subtle — yet this is where our compositional approach shines.

To verify `ccmlkem_ntt_forward`, we subdivide the problem along subroutine boundaries and write small Cryptol models describing `ccmlkem_ntt_forward`, the inner-loop body subroutine `ccmlkem_ntt_forward_layer`, and the optimized multiplication subroutine at the center, `ccmlkem_mult_partial`. Then we use SAW to compositionally prove that each C subroutine matches its Cryptol model from the inside out, starting from `ccmlkem_mult_partial` before expanding to verify  `ccmlkem_ntt_forward_layer` at each of the 7 `layer` arguments that it is called at by the outer loop in `ccmlkem_ntt_forward`. This separation allows us to split out freestanding optimizations, like pre-computations that can be easily verified purely with SAW, from the deeper but more complex optimizations. We use this idea with `ccmlkem_ntt_forward_layer` to verify its pre-computations separately from its use of Plantard multiplication, which we verify later in Isabelle.

#### Using refinement to practically assure correctness

To produce evidence that our corecrypto implementation is faithful to ML-KEM and ML-DSA, we want to prove strong functional correctness theorems about each of our C entry points. To do that, we verify each subroutine, and then we compose our results as we’ve done for `ccmlkem_ntt_forward` to produce a complete *refinement theorem*.

Refinement in this sense specifically formalizes the idea that some concrete implementation modeled as a function `f` correctly implements some abstract specification written as a function `g` in a particular context defined by relations `R` and `S`.

`R` and `S`, in turn, capture what it means for concrete and abstract inputs to correspond and for concrete and abstract outputs to correspond, respectively.

In the resulting setup, the claim “`f` refines `g` along `R` and `S`” means that for all inputs `x` and `y` related by `R`, the outputs `f(x)` and `g(y)` are guaranteed to be related via `S` — a relationship that can also be pictured like this:

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="refinement-dark.png">
  <img alt="" src="refinement.png" width="450">
</picture>
</div>

In Isabelle, we spell this relationship as “`(R ===> S) f g`” — hence the `===>` label on the grey rectangular cell connecting `f` to `g` along `R` and `S` in the image — and we use this more concise notation broadly throughout our verification project.

Refinement results matching this image conceptually and formally compose in two different but helpful ways, which we illustrate below. In the following image, the first kind of composition appears by arbitrary convention as a horizontal composition of refinement squares along a common functional edge. It appears on the left in the image below. Likewise, the second kind of composition appears as vertical composition along a common relational edge, depicted by the two squares being composed vertically on the right:

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="double-dark.png">
  <img alt="" src="double.png" width="600">
</picture>
</div>

We use both kinds of composition to join results conceptually across and formally within our tools. For example, while analyzing our `ccmlkem_ntt_forward` implementation of FIPS 203 Algorithm 9 above, we relied on our ability to conceptually compose our SAW refinement result using horizontal composition, with a matching Isabelle refinement result along the shared function `ntt_forward`. This is conceptually how we show that `ccmlkem_ntt_forward` transitively refines our Isabelle `NTT` specification function, which represents Algorithm 9: NTT(f) from FIPS 203:

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="composed-dark.png">
  <img alt="" src="composed.png" width="600">
</picture>
</div>

In our proofs, we frequently use this kind of composition when we mention low-level and high-level refinements. Above, the left-hand square represents a low-level refinement from C to Cryptol, while the right-hand square represents a high-level refinement from Cryptol to our Isabelle FIPS specification function, here `NTT`.

We also formally use the other vertical kind of composition many times inside each of our individual refinement results, for example, when we verify subroutine by subroutine that `ccmlkem_ntt_forward` transitively refines its specification. Our proof works by composing smaller refinement theorems for the subroutines that it, its model, and its specification call, such as `ccmlkem_ntt_forward_layer` and `ccmlkem_mult_partial` in C, `ntt_forward_layer` and `mult_partial` in Cryptol, and so on. Each of these composite results involves many vertical compositions along compatible relations, which are later composed horizontally to produce our complete results.

But while the compositional structure of our refinements allows us to build up our overall results piece by piece, practical assurance for cryptography depends not only on functional correctness results along *some* relations, but also on demonstrating that the right results hold on all relevant inputs, and that the relations we use match our intuitive notions of how concrete values and abstract values should correspond. For example, we want to know that *all* ciphertexts decrypt correctly, that signing works correctly for *all* valid keys, that errors are returned appropriately on *all* inputs where they are needed, and that the relations we use otherwise have the properties we expect.

For this reason, as a final step, we conclude our basic approach by validating that our refinement theorems match our expectations of strength, coverage, and formulation. For example, we carefully read our theorems’ statements, test their strength by using them to prove validation theorems, and validate the relations that appear in the refinement theorems’ statements. These relations must be right, in the sense that they must cover the inputs we expect — typically all inputs at the parameter assignments we use — must not inappropriately conflate any values, and must be consistent with the FIPS 203 and 204 interpretations of machine-word values.

### Verifying ARM64

In addition to proving functional correctness results for our C implementations, we also need to extend our functional correctness proofs to cover our hand-optimized and hardened ARM64 replacement subroutines.

To achieve this complete result, we use an extended approach to prove that the replacement ARM64 subroutines that we want to substitute are equivalent to the verified C subroutines they replace — and then we compose — here conceptually, not presently inside a single proof tool like Isabelle — the resulting equivalences with our earlier results in order to conclude that the implementation using the assembly is equivalent to the C one and therefore to the specification.

Our extended approach adds these four steps to those we stated previously for verifying C, for each proposed replacement subroutine:

1. **Import the corresponding C** **subroutine into Isabelle** via AutoCorres2, which translates C into Isabelle terms, automatically abstracts them, and puts assertions into the resulting terms that guard against undefined behavior.
2. **Import the ARM64 replacement into Isabelle** via our ARM64 model, which is an Isabelle interpreter for the subset of ARM64 instructions that we use in our implementation.
3. **Abstract both imported subroutines**. We use our new `refine_arm64` Isabelle command and a new Isabelle refinement framework to semi-automatically transform both subroutines into abstracted versions that are suitable for comparison.
4. **Prove** **that the imported subroutines are equivalent.** We prove the precise equivalence we want — `C_arm64_equivalence` — by proving several required technical conditions in Isabelle, including that the abstracted subroutines are equal.

#### An example: polynomial addition

Polynomial addition is a good optimization and hardening target, because it’s ubiquitous in loops in the encryption and decryption subroutines used by ML-KEM.  In corecrypto, it is implemented in C by the subroutine `ccmlkem_poly_add`, which adds two polynomials, represented as 256-element arrays of coefficients, element-wise:

```c
void ccmlkem_poly_add(
    int16_t coeffs[CCMLKEM_N],
    const int16_t a[CCMLKEM_N],
    const int16_t b[CCMLKEM_N])
{
    for (unsigned i = 0; i < CCMLKEM_N; i++) {
        coeffs[i] = a[i] + b[i];
    }
}
```

It is implemented in ARM64 by a replacement that adds coefficients in parallel, using vectorized instructions:

```asm
        .globl  _ccmlkem_poly_add
        .p2align        2
_ccmlkem_poly_add:
        BRANCH_TARGET_CALL
        save_vector_registers
        mov     x8, #(256/8)-2
        ldp     q0, q2, [x1], #16*2
        ldp     q1, q3, [x2], #16*2
0:
        add.8h  v4, v0, v1
        add.8h  v5, v2, v3
        ldp     q0, q2, [x1], #16*2
        ldp     q1, q3, [x2], #16*2
        stp     q4, q5, [x0], #16*2
        subs    x8, x8, #2
        b.gt    0b
        add.8h  v4, v0, v1
        add.8h  v5, v2, v3
        stp     q4, q5, [x0], #16*2
        restore_vector_registers
        ret
```

Both subroutines compute the same results, but the ARM64 version is faster and less exposed to being compiled in a surprising way. However, we still need to formally verify our functional correctness claim for it by using our extended approach.

Despite the large differences in form and dataflow between them, importing both subroutines into Isabelle and abstracting them fortunately produces the same ultimate functional form in both cases, the element-wise addition computation `return (map2 (+) xs ys)`, with preconditions that define in what concrete machine states and C program states the resulting equivalence theorem holds.

On the ARM64 side, this argument starts by using our Isabelle `ARM64_Import` importer to import the ARM64 instructions that comprise our ARM64 assembly implementation of polynomial addition, which produces a list named `poly_add_arm64` in Isabelle. Using our Isabelle ARM64 interpreter, model, and `refine_arm64` refinement command, we then semi-automatically abstract `poly_add_arm64` to produce a new Isabelle constant, `poly_add_abs`, that captures the abstract behavior of running the `poly_add_arm64` instructions. We then prove a lemma whose statement looks like this:

```isabelle
lemma poly_add_abs_eq:
  assumes [simp]: "length xs1 = 256" "length xs2 = 256"
  shows "poly_add_abs xs1 xs2 = return (map2 (+) xs1 xs2)"
```

This shows that `poly_add_abs` is equivalent to our abstract specification `return (map2 (+) xs1 xs2)` under length preconditions matching those implemented by `ccmlkem_poly_add`.

Next, on the C side, we also need to show that `ccmlkem_poly_add` suitably refines the same specification. The statement of that theorem looks like this:

```isabelle
lemma refines_sprop_ccmlkem_poly_add'_return:
  "refines_sprop
    (HArray 256 coeffs coeffsA + HArray 256 a aA + HArray 256 b bA)
    (ignoreE (ccmlkem_poly_add' coeffs a b))
    (return (map2 (+) aA bA))
    (λ_ coeffsA. HArray 256 coeffs coeffsA + HArray 256 a aA + HArray 256 b bA)"
```

It includes “HArray” heap-separation preconditions, a post-condition function (“λ”) that receives both the concrete and abstract computations’ results, the `ccmlkem_poly_add'` constant produced by AutoCorres2, and the `refines_sprop` generic refinement predicate.

Using our formal notion of `C_arm64_equivalence`, we state our final equivalence theorem for polynomial addition by giving heap preconditions under which both programs run, referencing Isabelle constants representing two subroutines we want to prove equivalent, and data that the ARM64 routine receives. Then, following proof steps that we elide here, we use Isabelle to check our desired equivalence proof, the statement of which is:

```isabelle
lemma C_arm64_equivalence_ccmlkem_poly_add:
  "C_arm64_equivalence
    (HArray 256 coeffs coeffsA + HArray 256 a aA + HArray 256 b bA) {} 0
    (ignoreE (ccmlkem_poly_add' coeffs a b))
    poly_add_arm64
    [ptr_val coeffs, ptr_val a, ptr_val b]"
  ... proof elided ...
```

#### Producing top-to-bottom results

To establish that our ARM64 replacements are functionally correct from top to bottom, we conceptually compose proven equivalence results, such as `C_arm64_equivalence_ccmlkem_poly_add`, with theorems proven as part of our basic approach — for example, showing that `ccmlkem_poly_add` is equivalent to a Cryptol model, and that this Cryptol model refines the FIPS polynomial-addition specification when both are translated into Isabelle.

Concretely, this latter theorem looks like this:

```
lemma poly_add_refine[refine_rules]:
  includes cryptol_syntax
  shows
  "(seq_list_all2n TYPE(256) (cword_word TYPE('a))
      ===> seq_list_all2n TYPE(256) (cword_word TYPE('a))
      ===> seq_list_all2n TYPE(256) (cword_word TYPE('a)))
   (ccmlkem_poly.poly_add`{'a::len}) ccmlkem_poly_HT.poly_add"
  unfolding ccmlkem_poly.poly_add_def ccmlkem_poly_HT.poly_add_def by refine
```

It shows via a series of smaller lemmas that our Isabelle formalization `ccmlkem_poly_HT.poly_add` of polynomial addition is refined by the Isabelle translation ``ccmlkem_poly.poly_add{`a::len}`` of our Cryptol model, both of which we show next.

`ccmlkem_poly_HT.poly_add` looks like this:

```isabelle
definition poly_add :: "'a word list ⇒ 'a word list ⇒ 'a :: len word list" where
 "poly_add xs ys = map2 (+) xs ys"
```

Its Cryptol counterpart ``ccmlkem_poly.poly_add{`a::len}``  is:

```haskell
poly_add : [256][16] → [256][16] → [256][16]
poly_add xs ys = zipWith (+) xs ys
```

We then check that this ``ccmlkem_poly.poly_add{`a::len}`` model that is implemented — here on all 256-element arrays of signed 16-bit coefficients — via the following SAW script:

```haskell
let ccmlkem_poly_add_spec = do {
  rp <- llvm_alloc (llvm_array 256 (llvm_int 16));
  (xr, xp) <- ptr_to_fresh_readonly "a" (llvm_array 256 (llvm_int 16));
  (yr, yp) <- ptr_to_fresh_readonly "b" (llvm_array 256 (llvm_int 16));

  llvm_execute_func [rp, xp, yp];
  llvm_points_to rp (llvm_term {{ poly_add xr yr }});
};

let main = do {
 m <- llvm_load_module "poly.bc";
 // ...
 time (llvm_verify m "ccmlkem_poly_add" [] false ccmlkem_poly_add_spec z3);
}
```

This script asserts that the `poly_add` Cryptol spec holds for `ccmlkem_poly_add` and checks this assertion on an LLVM bitcode compilation of `ccmlkem_poly_add` produced by `scripts/run-saw-verify.py` and stored in `poly.bc`. Verifying this SAW script shows that `ccmlkem_poly_add` is equivalent to the function given by the SAW specification `ccmlkem_poly_add_spec`, which when combined with our other theorems is the final piece needed to show that, up to our assumptions, our optimized ARM64 implementation of polynomial addition is correct with regard to the Isabelle specification of polynomial addition that we translated from FIPS.

## What we found

Our formal verification project uncovered issues that conventional testing alone would not reliably have caught — and as is common in such projects, the careful review of the verification work that we undertook uncovered additional issues.

Issues we discovered through this formal verification process include:

* **A missing reduction in ML-DSA.** In our early ML-DSA implementation, a reduction step was missing before an NTT inversion. Without this step, inputs to an intermediate computation could — in rare cases — fall outside the expected range and produce incorrect output. Our SAW contract verification for this routine caught this bug, and we fixed it early in our software engineering process.
* **An error in a published optimization proof.** Formal verification of the correctness of our Plantard arithmetic optimization revealed that the [published description](https://eprint.iacr.org/2022/956) of this optimization had an incorrect proof, meaning that the optimization might not work as described in all settings. As part of this work, we independently proved in Isabelle that this arithmetic is correct for the operation word size that we use in our implementation, and we shared our findings with the original authors.
* **Missing bookkeeping.** Our review of our verification work highlighted a part of the FIPS specifications about “destruction of intermediate values” that our proofs, which focus on functional correctness, do not cover. Further follow-up revealed a vector register clearing bug related to these requirements, which we fixed.

Each of these issues is of a kind that, under worst-case conditions, could have silently corrupted or disclosed the results of cryptographic computations had we not found and fixed them. Conventional known-answer test suites, written without the benefit of hindsight, would have been extremely unlikely to identify or warn about such issues.

## What our proofs show and what they don’t

Our proofs provide extraordinary evidence that corecrypto correctly implements the instantiations of ML-KEM and ML-DSA that we support on Apple products, as specified in FIPS 203 and FIPS 204. Yet we also believe that no formal verification project can provide absolute guarantees of correctness or security, even when combined with excellent conventional methods for other properties, such as side-channel resistance.

In practice, the benefits obtained from formal verification depend on the details:

* Specifications chosen, that is, the inputs and computations that are covered, as well as the properties specified.
* Verification tools, whose soundness affects the strength of the resulting argument that the hoped-for benefits are obtained.
* Critical evaluation of the formal verification results.

We discuss all of these in even greater detail in [`soundness.md`](./soundness.md).

## Epilogue

Functional correctness is a fundamental prerequisite of secure cryptographic implementation. Following this belief, we have demonstrated correctness results for the optimized and hardened implementations of both ML-KEM and ML-DSA now shipping in Apple corecrypto. In combination with strong conventional methods, we believe the types of formal methods we describe in this paper are the best avenue for obtaining maximum assurance of functional correctness for new implementations of complex cryptographic constructions. To enable critical evaluation of our work and help advance the state of the art of formal verification in widely deployed production cryptography, we’ve made the tools, theories, and approach that we built for this verification project publicly available [alongside](https://github.com/apple/corecrypto/blob/main/corecrypto_verify/README.md) this technical overview. We hope that by sharing these results, the broader security community is able to better evaluate our methods and, where suitable, adapt them for independent use.
