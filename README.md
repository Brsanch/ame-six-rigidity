# Stabilizer rigidity from separable reductions of six-party absolutely maximally entangled states

**Preprint. Not peer reviewed.**

Bryan Sanchez · Independent researcher · [ORCID](https://orcid.org/0009-0000-6080-5407) · v1.0.0 · 21 December 2026

[Read the paper](paper.pdf) · [LaTeX source](paper.tex) · [Citation](CITATION.cff) · [DOI 10.5281/zenodo.25507026](https://doi.org/10.5281/zenodo.25507026)

## Result

Take a pure state of six sites of prime dimension $p\ge5$ with every three-site marginal maximally mixed. Partition the sites into three pairs, discard one, and test whether the two surviving pairs are separable from one another. Under this promise the test is equivalent to $\operatorname{Tr}[(\rho_{AB}^{T_B})^3]=p^{-4}$.

Four is the minimum number of jointly attainable tests of this kind that can force equivalence to a Pauli stabilizer under six single-site unitaries. Every attainable triple has a counterexample. The four tests in the first four columns of equation (2) give an explicit sufficient choice.

Table 1 classifies the eight types in which a physical pair recurs. With labeled sites, 990 sets are sufficient, 105 admit counterexamples and 240 are impossible. The 30 sets without a repeated pair lie outside this classification. The result counts separate exact conditions, with no bound on copies, noise tolerance or arbitrary measurement settings.

## Checking the counts

Run from the top level with a POSIX shell and Python 3.9 or newer. The script uses the standard library and was tested with Python 3.12.3.

```sh
sh scripts/gate.sh
```

For each of the eight auxiliary graphs in Section 2 the script calculates the automorphism order, derives the overlap graph by disjointness of auxiliary edges, and compares both the overlap label and the number of labeled sets with the LaTeX table. It also checks the total of 1,335. The input graphs and the rule identifying the two stars come from the paper. The script does not check the quantum verdicts, prove that the eight graph types exhaust the domain, or certify the proofs.

## Rebuilding the paper

The source contains the bibliography. With TeX Live 2025 and pdfTeX 1.40.27, run the following in a clean copy.

```sh
export SOURCE_DATE_EPOCH=1797890400 FORCE_SOURCE_DATE=1
for pass in 1 2 3 4 5
do
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex || exit 1
done
```

## Use of AI

Bryan Sanchez posed the structural question about optimal quantum codes and directed the investigations of sharpness and generalization. OpenAI Codex developed the mathematical arguments and examples, searched the literature, performed algebraic and computational checks, and drafted and revised the manuscript. Separate Codex sessions examined the proofs for errors. These checks do not constitute independent human review or formal verification.

## License

The paper and accompanying materials are offered under [CC BY 4.0](LICENSE).
