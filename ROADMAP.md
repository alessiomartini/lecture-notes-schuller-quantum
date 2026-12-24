# Roadmap

## Setup
- [x] Repo skeleton (preamble, build, transcripts tool, empty main.tex)
- [x] Download captions / audio, run `tools/transcripts.py`
- [x] Pilot: first chapter written and compiled

## Parte I: TP-2 Theoretische Quantenmechanik (ch. 1-20)
- [x] Ch01 TP-2 L01 Experimentum crucis and quantum probabilities
- [x] Ch02 TP-2 L02 Path integral and elementary amplitudes
- [x] Ch03 TP-2 L03 Wave functions and the Schrödinger equation
- [x] Ch04 TP-2 L04 Single slit and uncertainty relation
- [x] Ch05 TP-2 L05 Hilbert spaces (Hilbert(t)räume)
- [x] Ch06 TP-2 L06 Spectral theorem (toddler version)
- [x] Ch07 TP-2 L07 Spectral theorem (general)
- [x] Ch08 TP-2 L08 Rigged Hilbert spaces (aufgetakelte Hilberträume)
- [x] Ch09 TP-2 L09 General framework of QM: states and observables
- [x] Ch10 TP-2 L10 General framework of QM: best possible prediction of measurement results
- [x] Ch11 TP-2 L11 General framework of QM: dynamics at and between measurements
- [x] Ch12 TP-2 L12 From the experimentum crucis to the general framework of QM
- [x] Ch13 TP-2 L13 Representations with respect to arbitrary observables (FAU.tv only, no YouTube id)
- [x] Ch14 TP-2 L14 Symmetries, in particular rotation symmetry and the angular-momentum algebra (FAU.tv only, no YouTube id)
- [x] Ch15 TP-2 L15 "Gluing together" quantum systems (FAU.tv only, no YouTube id)
- [x] Ch16 TP-2 L16 Addition of angular momenta and Clebsch-Gordan coefficients (FAU.tv only, no YouTube id)
- [x] Ch17 TP-2 L17 The quantum two-body problem (FAU.tv only, no YouTube id)
- [x] Ch18 TP-2 L18 The hydrogen atom (FAU.tv only, no YouTube id)
- [x] Ch19 TP-2 L19 The general uncertainty relation (FAU.tv only, no YouTube id)
- [x] Ch20 TP-2 L20 One-electron model of solid-state physics (FAU.tv only, no YouTube id)

## Parte II: Lectures on Quantum Theory (ch. 21-41)
- [x] Ch21 QT L01 Axioms of Quantum Mechanics
- [x] Ch22 QT L02 Banach Spaces
- [x] Ch23 QT L03 Separable Hilbert spaces
- [x] Ch24 QT L04 Projectors,bars and kets
- [x] Ch25 QT L05 Measure Theory
- [x] Ch26 QT L06 Integration of measurable functions
- [x] Ch27 QT L07 Self adjoint and essentially self-adjoint operators
- [x] Ch28 QT L08 Spectra and perturbation theory
- [x] Ch29 QT L09 Case study: momentum operator
- [x] Ch30 QT L10 Inverse Spectral Theorem
- [x] Ch31 QT L11 Spectral Theorem
- [x] Ch32 QT L12 Stone's theorem & construction of observables
- [x] Ch33 QT L13 Spin
- [x] Ch34 QT L14 Composite systems
- [x] Ch35 QT L15 Total spin of composite system
- [x] Ch36 QT L16 Quantum Harmonic Oscillator
- [x] Ch37 QT L17 Measurements, pure and mixed states (inventory title "Quantum Harmonic Oscillator" repeats L16)
- [x] Ch38 QT L18 The Fourier Operator
- [x] Ch39 QT L19 The Schrodinger Operator
- [x] Ch40 QT L20 Periodic potentials
- [x] Ch41 QT L21 Relativistic quantum theory outlook (inventory title "Periodic potentials" is wrong)

## Idee
- [ ] HTML version of the notes with collapsible examples/proofs (not possible in a PDF)

## Decisioni e cose provate
- 2026-12-17: TP-2 lectures 11-20 are written from the FAU.tv German subtitles (`raw/NNN-fau.de.vtt`, no hand transcription, no whisper). FAU.tv does not support a start time in the URL (`?t=` and `#t=` tried: the player stays at 0), so `\ts` for lectures without YouTube id links to the clip page (`\tsvideourl`) and the time is only in the tag text.

## Content review (formulas recomputed, statements and references checked)
- Chapters reviewed so far: all (1-41), 2026-12-24. Lecturer slips are corrected in square brackets, slips of the notes directly.

## Log
- 2026-12-24: content review started; stale cross-references to Part I/II resolved, all proofs in the proof environment.
- 2026-12-24: content review finished for all 41 chapters; every finding checked against the text (and the transcript where in doubt) before correcting.
- 2026-12-22: layout back to A4, one column: no right column, examples/proofs inline, course notes (grey) and history (brown) as real PDF comments (margin icon, text in popup); scroll build dropped; abstract says how the notes were made.
- 2026-12-18: written ch41 (QT lecture 21, last lecture: Schrödinger continuity equation, Newtonian vs relativistic spacetime, Klein-Gordon and Dirac without probability density, Fock space, standard model/Feynman diagrams, QFT foundations, Unruh/Hawking); the inventory title "Periodic potentials" is wrong, offset FAU-YouTube 0 checked; ch40/ch20 pointers fixed; paged build clean.
- 2026-12-18: written ch40 (QT L20: periodic potentials, first of two: class of potentials (periodic, piecewise continuous, bounded) and announced energy bands, solid-state example, generalised eigenvalue equation with rigged Hilbert spaces/Gelfand triple announced, complex E trick, fundamental solutions, entire dependence on E quoted, fundamental matrix with det 1 (proof), shifted solutions and M(a,E), translation operator and Bloch functions, Floquet's theorem quoted, 2x2 eigenvalue problem, lambda2=1/lambda1, boundedness gives lambda=e^{i theta}, Gamma(E)=cos theta, energy bands from smoothness of Gamma, numerical picture, student question on open intervals left open in class with the correction that the spectrum is closed, generalisations; offset 0 checked at four points against the whisper file; FAU vtt starts at the greeting, no gap, no filler),
- 2026-12-17: Part II transcripts from FAU.tv English subtitles (qtNNN-fau.vtt, late start filled from YouTube; offset FAU->YouTube measured on lecture 1 = 0, others unmeasured); written ch39 (QT L19: free Schroedinger operator on L2(R3), Fourier to the multiplication operator |p|^2, maximal domain and self-adjointness (real multiplication), spectrum [0,inf) purely continuous via resolvent sandwich, spherical coordinates, lambda=r^2 and the Stieltjes recipe, time evolution in Fourier space, convolution theorem, two domain mistakes repaired by it->it+eps, integral kernel (4 pi i t)^(-3/2) exp(-|x-y|^2/4it), spreading of the wave function with the late-time formula; offset 0 checked at five points against the whisper file), ch38 (QT L18: Schroedinger operators announced, Schwartz space on R^d, Fourier operator and hat notation, derivative/multiplication rules with proof, shift and scaling, inverse by Gaussian lemma (ODE proof) and regularisation, Parseval, extension to L2 by BLT; FAU vtt ends 1:55:26 only because of "Thank you" filler after the lecture end 1:38:24, offset 0 checked at start, middle and end; ch37 retitled "Measurements, pure and mixed states"), ch37 (QT L17, titled oscillator in the inventory but about measurements: spectral decomposition of H and P_H, scale and pointer, axiom 3 tr(P_H rho), pure states and the formula ||P_k phi||^2/||phi||^2 with eigenstate and superposition examples, collapse, preparation with meter and filter incl. maximal commuting set, mixed states with the dice device; offset 0 end only: vtt last cue 1:53:19 vs csv 1:53:33), ch36 (QT L16: no classical oscillator and the ambiguous quantisation rule, oscillator as L2(R) plus H, essential self-adjointness on the Schwartz space, ladder operators and H=hbar omega(a+a-+1/2), commutators, facts (A)-(D), E_n=hbar omega(n+1/2), Gaussian ground state and non-degeneracy, Hermite polynomials, ONB and essential self-adjointness quoted; offset 0 end only: vtt last cue 1:49:48 vs csv 1:50:15), ch35 (QT L15: spin-jA and spin-jB systems, lifted operators, total spin J_i with algebra proof, two eigenbases and Clebsch-Gordan coefficients, M=mA+mB, top J and top coefficient, descent with J_-, J=jA+jB-1 by orthogonality and normalisation with the lecturer's sign slip flagged, range of J and table size, conclusion; offset 0 end only: vtt last cue 1:54:48 vs csv 1:55:14), ch34 (QT L14: direct sum rejected, addendum to axiom 1, tensor product as completed quotient of pairs with inner product, simple tensors, basis and dimension, symmetrised/antisymmetrised, tensor product of operators and spectra, simple vs entangled via rho_psi; offset 0 end only: vtt 1:43:54/1:44:23 vs csv 1:44:36), ch33 (QT L13: orbital angular-momentum algebra on the Schwartz space, spin one half on C^2, Casimir and ladder operators, lambda=j(j+1), m=-j..j, pure spin-j systems; offset 0, end only: vtt 2:03:50 vs csv 2:04:23), ch32 (QT L12: one-parameter groups, Stone's theorem with full proof, cores, Q/P/L as generators, Schwartz space; offset FAU->YouTube 0, end only: vtt 1:51:54 vs csv 1:52:25), ch21 (QT L01: spectra against intervals, Stern-Gerlach, only probabilities, five axioms with the notions they use, spectral theorem preview) and ch22 (QT L02: norms, bounded maps, derivative unbounded, L(V,W) Banach with full proof, BLT theorem, dual space, strong/weak convergence; FAU-YouTube offset lecture 2 = 0 within 3 s) and ch23 (QT L03: Hilbert as Banach, dual, parallelogram/polarization, Cauchy-Schwarz, Hamel vs Schauder with the student objection, separable, l2, unitary maps, classification theorem with proof; offset lecture 3 = 0 checked at the end only: vtt ends 1:48:29, video 1:48:28) and ch24 (QT L04: projection onto orthonormal sets with Pythagoras and best approximation, closed subspaces, orthogonal complement, orthogonal projectors and converse, Riesz lemma with proof, bras and kets and the polemic; offset lecture 4 = 0 end only: vtt ends 1:44:00, video 1:44:10) and ch26 (QT L06: simple functions, Lebesgue integral of non-negative functions, Markov, monotone convergence, integrable/complex functions, dominated convergence, L^p seminorm and quotient, Banach, Hoelder, L2 Hilbert; offset lecture 6 = 0 end only: vtt ends 1:53:39, video 1:53:40) and ch27 (QT L07: adjoint reverses inclusions, symmetric, self-adjoint maximal, closable/closure/closed, A in A** in A*, essentially self-adjoint and unique extension, defect indices quoted, star-free criteria with full proof; offset lecture 7 = 0 end only: vtt ends 1:42:16, video 1:42:29; vtt and YouTube whisper both start mid-sentence, opening missing, noted in the chapter) and ch28 (QT L08: resolvent and spectrum, eigenvalues in the spectrum, pure point / embedded / purely continuous decomposition, point spectrum = eigenvalues with proof, perturbation theory with degeneracy to second order; offset lecture 8 = 0, vtt ends 2:07:23 = video) and ch29 (QT L09: momentum operator domain problem, AC and H1, interval with full P*, P**, defect indices (1,1), half line, circle essentially self-adjoint with cyclic H1, recipe, CCR/Stone-von Neumann outlook; offset lecture 9 = 0 end only: vtt ends 1:49:58, video 1:50:15) and ch25 (QT L05: sigma-algebras, measures and their properties, sigma-finite, generated and Borel sigma-algebras, Lebesgue measure, measurable maps, push-forward, null sets and almost everywhere; offset lecture 5 = 0 end only: vtt ends 1:45:35, video 1:45:50; ch24 title fixed bars -> bras). and ch30 (QT L10: spectral theorem statement and three-step recipe for P_A, PVM definition and properties, induced measures, integral against a PVM for simple, bounded (BLT) and unbounded functions with domains, inverse spectral theorem, functions of an operator; offset lecture 10 = 0 end only: vtt ends 1:54:17, video 1:54:20); ch31 (QT L11: f(A), Herglotz resolvent, Stieltjes inversion proof, first resolvent formula, spectral theorem, commutators and commuting unbounded operators; FAU-YouTube offset lecture 11 = 0 at the end)
^- 2026-12-17: transcripts from FAU.tv subtitles (tools/transcripts.py, \tsvideourl); completed ch11 from 1:24:30 to the end (projective evolution, collapse, preparation of states); written ch12-ch20 (ch20: periodic potential, fundamental matrix det 1, translation operator, Floquet, trace condition Gamma(E)=cos theta, energy bands; ch19: moments, general uncertainty relation with proof, Heisenberg, L1-L2, coherent states saturate the bound); ch18 (hydrogen: far behaviour, ansatz to Kummer equation, termination of 1F1, E_n = -13.6 eV/n^2, orbitals; two-body: centre of mass, reduced mass, spherical harmonics, radial equation, r^(l+1) boundary condition; addition of angular momenta, Clebsch-Gordan coefficients, lowering algorithm, j from |jA-jB| to jA+jB); ch15 (direct sum vs tensor product, (p,q)-tensors, separable/entangled, Fock space, fermions/bosons; symmetries, angular-momentum algebra, ladder operators, spin j; representations w.r.t. arbitrary observables: device as transition amplitude, family of tempered distributions, momentum = Fourier, position; ch12: time-of-flight momentum device, momentum representation as Fourier transform, momentum operator in momentum space).
- 2026-12-17: written ch11 up to 1:24:30 (Schrödinger equation for rays with proof, explicit time dependence, mixed states, Heisenberg picture, time-evolution operator and its unitarity, start of the projective dynamics); ch12-13 not written (no transcripts).
- 2026-12-13: written ch09 (states as rays, pure and mixed, observables as self-adjoint operators, commutator, [P_i,Q_j], measured values = spectrum, harmonic oscillator) and ch10 (only probabilities, trace class, measurement postulate tr(rho(E2-E1)), well-definedness, eigenvector case, bounded instruments, expectation value).
- 2026-12-13: written ch08 (rigged Hilbert spaces: Schwartz space, tempered distributions, delta and plane wave, lift of differential operators, spectrum as point/continuous, generalised eigenvalues of Q and P).
- 2026-12-13: written ch07 (Stieltjes integral, spectral families with four conditions, general spectral theorem, examples finite dimension and position operator on L2).
- 2026-12-13: written ch05 (Hilbert spaces: vector space, dual, inner product, Hamel vs Schauder, Hilbert, separable) and ch06 (measurement and self-adjoint operators, adjoint with domains, matrices excursus, Dirac notation polemic, eigenvalues, finite-dimensional spectral theorem); paged build clean for both. Lecture slips flagged in coursenotes (Schauder basis independence, index mix-ups).
- 2026-12-13: written ch03 (path composition, wave function, Schrödinger equation, A(eps)=sqrt(2 pi i hbar eps/m)) and ch04 (single slit, soft-slit Gaussian, extra broadening hbar^2 t^2/(m^2 b^2), heuristic uncertainty) from the transcripts; paged build clean. Ch04 formula (prefactor, exponent) recomputed because captions were garbled.
- 2026-12-13: written ch01 (experimentum crucis, amplitudes) and ch02 (path integral, postulate exp(iS/hbar)) from the transcripts; paged build clean for both (Overfull only in the not-yet-written ch12-ch20 stubs, long URLs in the Sources box). Transcript C01 ends at 1:41:39 of 1:49:00.
- 2026-11-29: tools/whisper*.py imports decode/transcribe from yt-transcripts/whisper_core.py; checked on a 30 s clip (distil-large-v3): output identical to the old script.
- 2026-11-29: raw captions/whisper output moved here from lecture-notes-schuller-courses (materials/transcripts/raw/C5, C2); transcripts.py now finds them by the csv column n: 32 transcripts (11 TP-2, 21 QT), before 0.
- 2026-11-29: tools/transcripts.py imports the shared core from the private repo yt-transcripts (clone it next to this repo); regenerated transcripts and videos.tex byte-identical.
- 2026-11-21: repo creato
