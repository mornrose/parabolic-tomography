# Parabolic tomography

**Research snapshot · v0.1.0**

[中文研究总览](prime/README.md) · [Main argument](prime/Tripling.md) · [Review notes](prime/Review.md) · [Reproduce the checks](#reproduce-the-checks) · [Citation and reuse](#citation-and-reuse)

Can the coherent-state probabilities of two distinct quantum states of rank at most two agree on three parabolas? These notes study what happens as the three heights approach one another. The manuscripts are in Chinese, with formulas in LaTeX.

**Research status.** The arguments are candidates for independent mathematical review. The general identification problem for three fixed heights remains open in this work.

## What the latest argument covers

The main example is the projective curve $L_1(x)=(1,x,x^2,x^4)^{\mathsf T}$. At step $k$, take the plane through the three points with parameters $x-a_k$, $x$, and $x+a_k$, where $a_k=1/(k(k+1))$. Write $D_n$ for the largest degree of the polynomial coordinates at node $n$ after removing common factors.

The [equal-spacing manuscript](prime/Tripling.md) proposes the following lower bound for a constant $c>0$ and all sufficiently large $n$.

$$
D_n \ge \exp\!\left(c\frac{\log n\,\log\log n}{\log\log\log n}\right).
$$

This would rule out a nonzero Bargmann–Fock limit **when the first local rescaling gives the specified simple flex**. The argument assumes locally uniform convergence of entire kernels of separation rank at most four. The three pairings must vanish exactly or decay faster than every fixed power of the spacing on complex compact sets along one sequence. See [Section 8](prime/Tripling.md) for the transfer from degree to zero multiplicity, [other height ratios](prime/General.md) for the extension, and [the moving-pole case](prime/OnePole.md) for further hypotheses that imply the required local model.

The notes leave open whether every possible Fock limit can be excluded, whether common factors occur only finitely often, and how much of the degree survives reduction modulo nearby primes. The [entire-kernel example](lab/Exact.md) has a limit outside Fock space.

## Reading order

Start with the latest argument. Earlier manuscripts retain the conclusions and open questions as they stood at that stage.

| Directory | Purpose | Suggested entry points |
| --- | --- | --- |
| [prime](prime/README.md) | Repeated splitting of poles and the resulting degree bound | [Proof](prime/Tripling.md), [resonance](prime/Resonance.md), [scope of the extension](prime/Extend.md) |
| [flex](flex/README.md) | Simple flexes, exact finite certificates and energy constraints | [Early cancellations](flex/Early.md), [local rescaling](flex/Windows.md) |
| [entropy](entropy/README.md) | Translation paths and growth of reduced degrees | [Results](entropy/Results.md), [six local windows](entropy/Flex.md), [reciprocal sums](entropy/Harmonic.md) |
| [lab](lab/README.md) | Entire kernels, growth constraints and finite-order Fock approximations | [Growth](lab/Growth.md), [exact splitting](lab/Exact.md), [Fock construction](lab/Fock.md) |
| [background](background/README.md) | Earlier arguments cited by the manuscripts | [Threefold bound](background/triple_poles.md), [formal corrections](background/controlled_jets.md) |

## Reproduce the checks

The tested environment uses Python 3.9.6 and a C++17 compiler. The [pinned Python dependencies](requirements.txt) cover all four stages. Once the packages are installed, the checks run offline. The full suite also needs the compiler on your PATH.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python verify_snapshot.py
.venv/bin/python verify_snapshot.py --full
```

The default command runs 15 checks. The full command includes all 22 checks, compiles the C++ search in a temporary directory and recomputes the larger finite-field certificates. The second run can take several minutes. The runner compares output with the saved text records and allows the numerical integration script to use its stated tolerance. It does not modify the records. Keep Python assertions enabled.

One check follows three levels of splitting in characteristic 379. Compare [the script](prime/three_levels.py) with [the nine paths](prime/three_levels.txt). These finite tests check algebra, examples and certificates. They cannot certify the asymptotic argument or the analytic steps of the proofs.

## Citation and reuse

For the manuscripts and computations, we suggest the following citation. Machine-readable metadata are in [CITATION.cff](CITATION.cff).

> mornrose (2026). *Parabolic tomography*. [Research snapshot v0.1.0](https://github.com/mornrose/parabolic-tomography/tree/59e69b56f756b1b1cd9c82e35898ec29c3f9c952).

| Material | Terms |
| --- | --- |
| Mathematical manuscripts, review notes and documentation | [CC BY 4.0](LICENSES/CC-BY-4.0.txt) |
| Verification code, executable examples and dependency lists | [MIT](LICENSES/MIT.txt) |
| Pure computational data, including inputs and saved results | [CC0 1.0](LICENSES/CC0-1.0.txt) |

See [LICENSE](LICENSE) for the scope of each grant. When sharing manuscript text under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credit **mornrose**, link to the source and license, and indicate any changes. Include the MIT copyright and permission notices when distributing copies or substantial portions of the code. Attribution for CC0 data is optional.

## Provenance and review

The [contribution statement](CONTRIBUTIONS.md) describes the human research direction, AI-assisted drafting and programming, and review by separate AI sessions from the same model family. External peer review, formal verification and priority assessment remain outstanding.

The snapshot includes the four stages of this research and the earlier supporting proofs they cite. The mathematical notes retain their original wording, with minor whitespace cleanup. The repository adds navigation, a combined dependency list and a verification runner. For prior work and the limits of the search, see the literature notes in [prime](prime/Literature.md), [flex](flex/Literature.md), [entropy](entropy/Literature.md) and [lab](lab/Literature.md).
