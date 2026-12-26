# PC-2737 — A continuum of rotating patch profiles and the first correction at a corner

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Selected timestamped actions](trace/actions.jsonl)

For all $\mu$ through $1/9$ we prove existence on a compact connected set of solutions. For any continuous solution throughout the parameter range of the question we obtain the exact first correction to the corner slope. This determines the only possible direction of global pointwise ordering for a family starting at zero. We also prove uniform subsequential convergence as $\mu\to0$ under a uniform height bound.

The existence of a continuous pointwise ordered selection over $[0,1/2]$ remains open in our work.

## Verification

The proof is analytic. To reproduce the [rational checks](check.txt) use Python 3.9 or later with assertions enabled. The second, optional [numerical comparison](numerics.txt) needs mpmath.

~~~sh
python3 -B submission/check.py
python3 -B submission/numerics.py
~~~

The rational script verifies the constants of the height and coefficient estimates, with four negative controls. The numerical script compares two expressions for the height integral and uses a separate angular Fourier series to evaluate the diagonal correction. Neither script proves existence of a fixed profile.

To reproduce the PDF with Pandoc and pdfLaTeX, run

~~~sh
pandoc submission/proof.md --number-sections -s -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.pdf
~~~

Tools included OpenAI Codex (gpt-6.3-astra high), Python, mpmath, Pandoc, pdfLaTeX, Poppler, curl, GitHub tools and web search.
