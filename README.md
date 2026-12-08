# OrganicChemistryPE — The "Pro Enough" Guide to Organic Chemistry

A friendly, pattern-first, zero-gatekeeping introduction to organic chemistry for curious students, young engineers, and self-learners. Read skeletal structures fluently, see 3D shape and chirality, trace electron flow with curved arrows instead of memorizing 400 flashcards, decode IR/MS/NMR spectra, and troubleshoot mechanisms without panicking.

## Files in This Repository

- **[`pro-enough-organic-chemistry-guide.md`](pro-enough-organic-chemistry-guide.md)** — Full Markdown source (with MathJax `mhchem` equations, Mermaid flowcharts, tables, Try It Yourself exercises, and custom SVG figures).
- **[`pro-enough-organic-chemistry-guide.html`](pro-enough-organic-chemistry-guide.html)** — Standalone, offline, print-ready HTML handout (all SVGs and diagrams inlined).
- **[`pro-enough-organic-chemistry-guide.pdf`](pro-enough-organic-chemistry-guide.pdf)** — Ready-to-share Letter PDF edition.
- **[`figures/`](figures/)** — 10 custom vector SVG figures plus [`figures/make_figures.py`](figures/make_figures.py) to regenerate them from scratch.

## What's Inside

1. **Part 1: Speaking the Language of Carbon (§1–§7)** — Why organic chemistry matters (90-second history from Wöhler's 1828 urea synthesis to modern medicines + safety first), why carbon is the LEGO champion ($sp^3/sp^2/sp$ hybridization), reading and drawing line-angle skeletal structures, the 12 core functional groups cheat-map, IUPAC naming basics, resonance & electron delocalization, and the ARIO organic acid-base rule.
2. **Part 2: Shape in 3D — Conformations & Stereochemistry (§8–§12)** — Newman projections and butane's rotational energy profile, cyclohexane chair conformations and ring flips (axial vs. equatorial), chirality and Cahn–Ingold–Prelog ($R/S$) rules, enantiomers/diastereomers/meso compounds and alkene $E/Z$ geometry, plus optical activity and chiral resolution.
3. **Part 3: How Reactions Actually Happen — Curved Arrows & The Big Four (§13–§18)** — Reading and pushing curved arrows (nucleophiles, electrophiles, leaving groups, carbocations & rearrangements), substitution ($\text{S}_\text{N}2$ vs. $\text{S}_\text{N}1$), elimination ($\text{E}2$ vs. $\text{E}1$, Zaitsev vs. Hofmann), the master $\text{S}_\text{N}2/\text{S}_\text{N}1/\text{E}2/\text{E}1$ decision framework, alkene & alkyne additions, and radical chain reactions.
4. **Part 4: Carbonyls, Aromatics & Seeing Invisible Molecules (§19–§24)** — Alcohols, ethers, and epoxides (oxidation ladder and ring opening), aromaticity & Hückel's $4n+2$ rule with Electrophilic Aromatic Substitution, aldehydes & ketones (Grignards, hydrides, acetals, Wittig), carboxylic acids & derivatives (reactivity ladder & soap saponification), enolates & Aldol/Claisen C–C bond building, and spectroscopy (IHD, Mass Spec, IR, $^1\text{H}$ and $^{13}\text{C}$ NMR).
5. **Part 5: Running Hands-On Project — From Willow Bark to Aspirin & Beyond (§25–§30)** — Dissecting aspirin, acetaminophen, and ibuprofen side by side (with Python pH ionization check), planning conceptual retrosyntheses on paper, cracking three IR + MS + NMR unknown-molecule detective cases, safe kitchen-bench paper chromatography ($R_f$ values) & emulsion labs, and interactive 3D verification with MolView & ball-and-stick models.
6. **Part 6: Real-World Organic Chemistry & Troubleshooting (§31–§34)** — Synthetic polymers (addition vs. condensation), biomolecules (sugars, proteins, lipids, DNA/RNA), modern catalysis/SMILES/Green Chemistry, and a 7-step *"My mechanism, synthesis, or spectrum makes no sense — now what?"* troubleshooting playbook.
7. **Appendix A:** The "Pro Enough" Organic Chemistry Cheat Sheet (functional groups, ARIO & $\text{p}K_a$ ladder, $\text{S}_\text{N}/\text{E}$ matrix, reagent toolbox, IR & NMR shift tables).
8. **Appendix B:** Generous A–Z Glossary of Organic Chemistry terms and reagent abbreviations.
9. **Appendix C:** Where to Learn More (classic books, free OpenStax textbook, MolView, PubChem, SDBS spectra, and YouTube channels).
10. **Appendix D:** Complete Answers to the Try It Yourself Problems (§1–§34).

## Build

Regenerate the custom SVG figures:
```bash
uv run --no-project --with matplotlib --with numpy --with scipy python figures/make_figures.py
```

Rebuild the standalone HTML and PDF from the Markdown source:
```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-organic-chemistry-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-organic-chemistry-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
