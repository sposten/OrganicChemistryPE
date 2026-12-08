# The "Pro Enough" Guide to Organic Chemistry

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! Mention "organic chemistry" in a college hallway and half the room flinches. Generations of pre-med students, biology majors, and engineers have been told that organic chemistry—*orgo*, if you like short names—is a ruthless weed-out class built on memorizing 400 flashcards of mysterious hexagon doodles and exotic reagents at 2 a.m.

Here is the secret nobody tells you on Day 1: **organic chemistry is not a memorization marathon.** Almost every reaction you will ever meet follows a tiny handful of patterns about **where electrons want to go**—electron-rich spots reaching out to electron-poor spots, acids handing protons to bases, electrons spreading out through resonance, and bulky 3D shapes bumping into each other. Once you learn to read those four forces, the fog lifts and those scary hexagons start making startling amounts of sense.

You don't need a PhD in total synthesis to be **Pro Enough** at organic chemistry. Being Pro Enough here means you can read skeletal structures without blinking, see a molecule's 3D shape and handedness in your head, predict which protons are acidic and which reactions will win without flipping through a giant textbook, trace electron flow with curved arrows, read real IR, Mass Spec, and NMR spectra to identify unknown compounds, and immediately catch the classic mistakes when a mechanism or synthesis goes sideways.

If you want a friendly refresher on atoms, moles, electronegativity, Lewis structures, pH, and thermodynamics before diving in, keep *The "Pro Enough" Guide to Chemistry* close by—it is the direct companion to this book. Here, we pick up right where general chemistry hands carbon the microphone: Part 1 teaches you the language of carbon, Part 2 moves into 3D shape and chirality, Part 3 unlocks curved arrows and the Big Four reaction pathways, Part 4 covers carbonyls, aromatics, and spectroscopy, Part 5 ties everything together in our running hands-on project (**"From Willow Bark to Aspirin & Beyond: Reading, Designing & Verifying Real Molecules"**), and Part 6 walks through polymers, biomolecules, modern green chemistry, and a fast troubleshooting playbook for when a mechanism or spectrum makes zero sense.

Let's turn carbon's weirdest reputation into your favorite mental superpower.

*Last updated: December 2026. The core rules of organic structure, reactivity, and spectroscopy do not go out of date, though free 3D molecular viewers, spectral databases, and laboratory safety standards evolve over time—always check current tool links and Safety Data Sheets (SDS) before running any wet-lab work.*

---

## Part 1: Speaking the Language of Carbon

### 1. Why Organic Chemistry Matters (and the 90-Second History)

Walk into your kitchen or bathroom and look around. The caffeine in your morning mug, the soap on the sink, the ibuprofen in the medicine cabinet, the vanilla aroma in your pantry, the polyester thread in your jacket, the OLED emitter glowing in your phone screen, and the DNA coiled inside every cell of your body all have one thing in common: **they are carbon-based organic molecules.**

Originally, "organic" just meant "coming from living things." Today, organic chemistry is simply the chemistry of **carbon compounds** (with a few tiny inorganic exceptions like $\ce{CO2}$, carbon monoxide, and carbonate salts such as baking soda). Out of more than 100 elements on the periodic table, carbon gets an entire two-semester branch of science all to itself because it forms more known compounds than every other element combined—tens of millions and counting.

#### The 90-Second History Lesson

1. **Pre-1828 — The "Vital Force" Myth:** Early chemists believed organic molecules could *only* be built inside living organisms by a mystical *vis vitalis* ("vital force"). Rocks and salts were inorganic; sugar, vinegar, and urea belonged strictly to biology.
2. **1828 — Friedrich Wöhler Breaks the Wall:** In Berlin, young German chemist Friedrich Wöhler tried to make an ordinary inorganic salt, ammonium cyanate ($\ce{NH4OCN}$), from inorganic starting materials. When he heated it, out came crystals of **urea** ($\ce{(NH2)2CO}$)—a well-known organic compound found in urine. He famously wrote to his mentor Berzelius that he could make urea *"without needing a kidney, whether of man or dog."* Vitalism died on the spot, and synthetic organic chemistry was born.
3. **1856–1865 — Dyes, Rings, and Structural Formulas:** Eighteen-year-old William Henry Perkin tried to synthesize the antimalarial drug quinine from coal tar, missed completely, and accidentally invented **mauveine**, the first synthetic purple dye—launching the modern chemical and pharmaceutical industries. Soon after, August Kekulé proposed that benzene ($\ce{C6H6}$) is a six-carbon ring, giving chemists the geometric language of rings and chains we still draw today.
4. **1897 to Today — Medicines, Polymers, and Molecular Design:** Felix Hoffmann at Bayer acetylated salicylic acid (originally isolated from willow bark) to produce **aspirin**, showing that tweaking one single functional group can turn a stomach-irritating plant extract into a world-changing medicine. Over the next century, organic chemists built antibiotics, nylon, silicone, liquid-crystal displays, and targeted cancer drugs—all by applying the exact electron-flow rules you are about to learn.

#### Safety and Ethics First (Read Before Touching Anything)

This guide is strictly **educational and conceptual**. When we draw mechanisms, analyze medicines, or plan syntheses on paper, we are learning how molecules behave—not running a home chemistry lab.

> [!CAUTION]
> **Home and Lab Safety Non-Negotiables:**
> - **Never mix household bleach ($\ce{NaClO}$) with ammonia, vinegar, or toilet-bowl acids.** Bleach plus ammonia releases toxic chloramine vapors; bleach plus acid releases deadly chlorine gas ($\ce{Cl2}$).
> - **Stay strictly to safe kitchen demonstrations at home.** Every physical experiment in Part 5 uses harmless household materials (water, washable markers, coffee filters, cooking oil, vinegar, dish soap, rubbing alcohol with good ventilation). Never attempt organic synthesis in a kitchen, dorm, or unvented space.
> - **Zero dangerous recipes:** You will find zero instructions here for illicit drugs, explosives, chemical weapons, or hazardous toxins. Real organic chemistry labs use fume hoods, splash goggles, nitrile gloves, fire-rated solvent cabinets, and formal Safety Data Sheets (SDS) for a reason.

> **Try It Yourself (3 mins):** Grab three everyday products near you—a shampoo bottle, a pain reliever, or a snack wrapper—and read the ingredient list. Write down five chemical names that end in `-ol`, `-ene`, `-one`, `-ate`, or `-ic acid`. Save that list; by Section 4 you will be able to spot the exact reactive atoms hiding inside every single one of those names.

---

### 2. Why Carbon Is the LEGO Champion: Hybridization & 3D Geometry

Why does life—and modern materials science—run on carbon instead of silicon, iron, or oxygen? Think of atoms as LEGO bricks with a fixed number of connector studs (the number of covalent bonds they prefer to form when neutral):

| Atom | Typical Neutral Bonds | Typical Lone Pairs | Role in Organic Molecules |
| :--- | :---: | :---: | :--- |
| **Hydrogen ($\ce{H}$)** | 1 | 0 | End-cap; fills empty carbon slots |
| **Halogens ($\ce{F, Cl, Br, I}$)** | 1 | 3 | End-caps and great leaving groups |
| **Oxygen ($\ce{O}$)** | 2 | 2 | Polar handles, alcohols, carbonyls, ethers |
| **Nitrogen ($\ce{N}$)** | 3 | 1 | Basic lone pairs, amines, amides, DNA bases |
| **Carbon ($\ce{C}$)** | **4** | **0** | **The structural backbone: chains, branches, rings, double & triple bonds** |

Carbon sits smack in the middle of Row 2 of the periodic table with **4 valence electrons** and moderate electronegativity ($2.55$). It doesn't desperately rip electrons away like fluorine, nor give them away like sodium. Instead, it **shares** electrons cleanly with itself and with $\ce{H}$, $\ce{O}$, $\ce{N}$, $\ce{S}$, $\ce{P}$, and halogens, building strong carbon–carbon ($\ce{C-C}$) bonds that can chain together for thousands of atoms without falling apart.

#### Hybridization: Mixing Orbitals to Build 3D Shapes

In general chemistry *(see The "Pro Enough" Guide to Chemistry)*, you met spherical $s$ orbitals and dumbbell-shaped $p$ orbitals. A bare carbon atom's $2s$ and three $2p$ orbitals are at $90^\circ$ to each other—yet methane ($\ce{CH4}$) has four completely identical $\ce{C-H}$ bonds pointing to the corners of a regular tetrahedron at **$109.5^\circ$**.

How does carbon do that? It blends its $2s$ orbital with one, two, or all three $2p$ orbitals into **hybrid orbitals** shaped to keep electron pairs as far apart as possible (VSEPR theory in action). You only need three flavors of carbon hybridization—ever:

| Hybridization | Orbitals Mixed | Bond Types on Carbon | Geometry & Ideal Angle | Leftover Unhybridized $p$ Orbitals | Example |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **$sp^3$** | $s + p + p + p$ | 4 single ($\sigma$) bonds | **Tetrahedral** ($109.5^\circ$) | 0 | Ethane ($\ce{CH3-CH3}$) |
| **$sp^2$** | $s + p + p$ | 3 $\sigma$ bonds + 1 $\pi$ bond (a double bond) | **Trigonal planar** ($120^\circ$) | 1 | Ethylene ($\ce{CH2=CH2}$) |
| **$sp$** | $s + p$ | 2 $\sigma$ bonds + 2 $\pi$ bonds (triple bond or two doubles) | **Linear** ($180^\circ$) | 2 | Acetylene ($\ce{HC#CH}$) |

#### Sigma ($\sigma$) vs. Pi ($\pi$) Bonds: Why Single Bonds Spin and Double Bonds Lock

This single distinction explains half of stereochemistry and alkene reactivity:

- A **sigma ($\sigma$) bond** is formed by **head-on overlap** directly between two nuclei. Like a wheel on an axle, you can spin the atoms freely around a single $\sigma$ bond without breaking the overlap.
- A **pi ($\pi$) bond** is formed by **side-by-side overlap** of two parallel unhybridized $p$ orbitals hovering *above and below* the $\sigma$ bond. Try twisting one end of a double bond by $90^\circ$: the parallel $p$ orbitals stop lining up, which **breaks the $\pi$ bond**. That costs roughly $260\ \text{kJ/mol}$, so double bonds stay locked flat at room temperature.
- **Bond length and strength:** More $s$-character pulls electrons closer to the nucleus (since $s$ orbitals sit closer to the nucleus than $p$ orbitals). Therefore, carbon–carbon bonds get **shorter and stronger** as you move from single to double to triple:
    - $\ce{C-C}$ ($sp^3$): length $\approx 1.54\ \text{Å}$, bond dissociation energy $\approx 347\ \text{kJ/mol}$
    - $\ce{C=C}$ ($sp^2$): length $\approx 1.34\ \text{Å}$, total energy $\approx 614\ \text{kJ/mol}$ (so the $\pi$ bond alone is weaker—about $267\ \text{kJ/mol}$—which is why $\pi$ bonds react first!)
    - $\ce{C#C}$ ($sp$): length $\approx 1.20\ \text{Å}$, total energy $\approx 839\ \text{kJ/mol}$

> [!TIP]
> **Fast hybridization shortcut:** Count the **steric number** (number of attached atoms + number of lone pairs on the atom). Steric number 4 = $sp^3$; steric number 3 = $sp^2$; steric number 2 = $sp$. *(Watch out for one famous exception coming in Section 6: a lone pair next to a $\pi$ bond can delocalize by resonance and promote an atom from $sp^3$ to $sp^2$!)*

> **Try It Yourself (3 mins):** Identify the hybridization ($sp^3$, $sp^2$, or $sp$) and ideal bond angle of every carbon atom in:
>
> 1. Propane: $\ce{CH3-CH2-CH3}$
> 2. Propene: $\ce{CH2=CH-CH3}$
> 3. Acetonitrile: $\ce{CH3-C#N}$
>
> *(Check your work in Appendix D!)*

---

### 3. Reading and Drawing Line-Angle (Skeletal) Structures

If organic chemists wrote out every `C` and `H` in cholesterol ($\ce{C27H46O}$), a single reaction page would look like a dense alphabet soup. Instead, organic chemistry uses **line-angle** (or **skeletal**) **structures**—a sleek visual shorthand that takes ten minutes to learn and saves hundreds of hours forever after.

![Translation from full Lewis structures to condensed formulas and line-angle skeletal drawings for 1-propanol, acetone, and cyclohexene](figures/fig01_skeletal_translation.svg)
*Figure 1. Three ways to write the exact same molecules. Line-angle (skeletal) drawings hide the `C` labels and `C–H` hydrogens so the carbon skeleton and reactive functional groups jump right off the page.*

#### The Four Golden Rules of Skeletal Structures

1. **Every bend (vertex) and every bare line end is a carbon atom.** Count the vertices and endpoints of a 3-segment zigzag and you get 4 carbons (butane).
2. **Hydrogens attached to carbon are invisible—you infer them by subtracting from 4.** Because neutral carbon *always* makes 4 bonds, any carbon showing 1 bond has **3 implied H's** ($\ce{-CH3}$); 2 bonds means **2 implied H's** ($\ce{-CH2-}$); 3 bonds means **1 implied H** ($\ce{-CH<}$); and 4 bonds means **0 implied H's**.
3. **Heteroatoms (anything other than C or H) and hydrogens attached to heteroatoms MUST be written out.** You always draw `O`, `N`, `S`, `Cl`, `Br`, and you always write `OH`, `NH2`, or `SH`—never leave a bare line ending at nothing if it's supposed to be an oxygen!
4. **Formal charges MUST be drawn explicitly.** If a carbon carries a `+` charge (a carbocation, only 3 bonds) or a `−` charge (a carbanion, 3 bonds + 1 lone pair), the charge tells you *not* to assume 4 bonds. Lone pairs on neutral $\ce{O}$, $\ce{N}$, and halogens are often omitted in textbooks, but you should always know they are there (2 lone pairs on neutral $\ce{O}$, 1 on neutral $\ce{N}$, 3 on neutral halogens).

#### Quick Formal Charge Check

Whenever an atom looks unusual—like an oxygen with 3 bonds ($\ce{H3O+}$) or a nitrogen with 4 bonds ($\ce{NH4+}$)—compute its **formal charge**:

$$\text{Formal Charge} = (\text{Valence } e^-) - (\text{Nonbonding } e^-) - (\text{Number of Bonds})$$

Let's test it on the oxygen in hydronium ($\ce{H3O+}$): oxygen has 6 valence electrons, 1 lone pair (2 nonbonding electrons), and 3 bonds: $6 - 2 - 3 = +1$. Test it on a hydroxide ion ($\ce{HO-}$): 6 valence electrons, 3 lone pairs (6 nonbonding electrons), 1 bond: $6 - 6 - 1 = -1$. After a few days of practice, you won't even need the formula:

- **Oxygen:** 1 bond = `−1`, 2 bonds = `0`, 3 bonds = `+1`.
- **Nitrogen:** 2 bonds = `−1`, 3 bonds = `0`, 4 bonds = `+1`.
- **Carbon:** 3 bonds + lone pair = `−1`, 4 bonds = `0`, 3 bonds + empty orbital = `+1`. **Never 5 bonds!**

#### Why Zigzags and 120° Angles?

Skeletal chains are drawn as zigzags at roughly $120^\circ$ angles rather than straight horizontal lines. Why? First, $109.5^\circ$ ($sp^3$) and $120^\circ$ ($sp^2$) bonds really *are* bent, not straight. Second, if you drew a straight line for a chain of single bonds, you couldn't tell where one carbon ended and the next began! The one place you *do* draw a straight $180^\circ$ segment is across a **triple bond** ($\ce{C#C}$), because $sp$-hybridized carbons truly are linear.

> **Try It Yourself (4 mins):**
> 1. Count the molecular formula ($\ce{C}_x\ce{H}_y\ce{O}_z$) of **cyclohexene** from the skeletal hexagon in Figure 1 by counting implied hydrogens at every vertex.
> 2. Draw (on scratch paper) the skeletal structure of **isopropanol** (rubbing alcohol, $\ce{CH3CH(OH)CH3}$) and **2-methylbutane** ($\ce{(CH3)2CHCH2CH3}$). Double-check that no carbon has more than 4 bonds!

---

### 4. The Functional Groups Cheat-Map

Here is the best mental shortcut in all of organic chemistry: **carbon–carbon and carbon–hydrogen single bonds (alkanes) are mostly boring scaffolding.** They burn if you light a match, and otherwise they sit there minding their own business.

Almost all the interesting chemistry—what a molecule smells like, whether it dissolves in water or oil, whether it acts as an acid, a base, a medicine, or a plastic—happens at its **functional groups**: small, recurring clusters of heteroatoms or $\pi$ bonds plugged onto the carbon skeleton. Think of the alkane chain as a LEGO chassis and functional groups as the wheels, headlights, batteries, and USB ports.

![Visual gallery of the 12 core reactive functional groups in organic chemistry with skeletal drawings and everyday examples](figures/fig02_functional_groups.svg)
*Figure 2. The 12 core functional groups you will encounter across 95% of organic chemistry. Notice how oxygen (red) and nitrogen (blue) create polar spots where reactions begin.*

#### Reading the Gallery by Family

Instead of memorizing 12 isolated cards, group them into **three intuitive families**:

1. **Hydrocarbon $\pi$-bond groups (electron-rich clouds):**
    - **Alkene ($\ce{C=C}$):** Contains a reactive $\pi$ bond that acts as a nucleophile. Found in olive oil (oleic acid), rubber, and ripening hormone ethylene.
    - **Alkyne ($\ce{C#C}$):** Linear triple bond; terminal alkynes ($\ce{R-C#C-H}$) even have a weakly acidic proton ($\text{p}K_a \approx 25$).
    - **Aromatic / Arene (Benzene ring):** Six carbons in a flat ring with a specially stabilized circle of 6 delocalized $\pi$ electrons. Far tougher and less reactive than ordinary alkenes (Section 20).

2. **Single-bonded heteroatom groups ($\ce{C-X}$, $\ce{C-O}$, $\ce{C-N}$):**
    - **Alkyl Halide ($\ce{R-X}$, where $\ce{X = F, Cl, Br, I}$):** Electronegative halogen pulls electron density off carbon, making that carbon electron-poor ($\delta+$) and ready for substitution or elimination.
    - **Alcohol ($\ce{R-OH}$):** Polar, forms strong hydrogen bonds (which raises boiling points and boosts water solubility). Can act as a weak acid or weak base.
    - **Ether ($\ce{R-O-R'}$):** Oxygen sandwiched between two carbons. No $\ce{O-H}$ hydrogen bond donor, so ethers have low boiling points and make calm, unreactive laboratory solvents (like THF and diethyl ether).
    - **Amine ($\ce{R-NH2}$, $\ce{R2NH}$, $\ce{R3N}$):** Nitrogen's lone pair makes amines the classic **organic bases** (and often gives low-molecular-weight amines a distinctly fishy odor!).

3. **The Carbonyl Superfamily (all built around $\ce{C=O}$):**
   The carbonyl carbon ($\ce{C=O}$) is doubly bonded to greedy oxygen, giving it a strong $\delta+$ charge. What's attached next to the $\ce{C=O}$ decides the group's personality:
    - **Aldehyde ($\ce{R-CHO}$):** Carbonyl at the *end* of a chain (bonded to at least one $\ce{H}$). Responsible for warm aromas like cinnamaldehyde (cinnamon) and vanillin (vanilla).
    - **Ketone ($\ce{R-CO-R'}$):** Carbonyl in the *middle* of a chain (flanked by two carbons). Acetone (nail-polish remover) and carvone (spearmint/caraway) are ketones.
    - **Carboxylic Acid ($\ce{R-COOH}$):** Carbonyl plus $\ce{-OH}$. Sour-tasting weak organic acids—acetic acid in vinegar, citric acid in lemons, salicylic acid in willow bark.
    - **Ester ($\ce{R-COOR'}$):** Carbonyl plus $\ce{-OR'}$. Famous for fruity fragrances (banana, pineapple, apple) and for linking salicylic acid into aspirin.
    - **Amide ($\ce{R-CONH2}$, $\ce{R-CONHR'}$, $\ce{R-CONR'2}$):** Carbonyl plus nitrogen. Rock-solid resonance-stabilized bonds that stitch amino acids together into proteins (peptide bonds) and form nylon and acetaminophen.

> [!NOTE]
> **Careful! An amide is NOT a "ketone + amine," and a carboxylic acid is NOT a "ketone + alcohol."** When an $\ce{-OH}$, $\ce{-OR}$, or $\ce{-NH2}$ sits *directly* attached to a $\ce{C=O}$ carbon, their orbitals talk to each other through resonance, creating a completely new functional group with its own chemistry. If there is even one $\ce{-CH2-}$ carbon separating them, *then* they are two separate functional groups.

#### Intermolecular Forces in 20 Seconds

You can predict relative boiling points and water solubility just by glancing at a molecule's functional groups:

- **Hydrogen-bond donors + acceptors** ($\ce{-COOH}$, $\ce{-OH}$, $\ce{-NH2}$, $\ce{-CONH-}$) stick tightly to each other and to water → **highest boiling points**, soluble in water if the nonpolar carbon tail is short (roughly $\le 4\text{--}5$ carbons per polar group).
- **Polar dipole-dipole molecules** (aldehydes, ketones, esters, ethers, halides) → **medium boiling points**.
- **Nonpolar hydrocarbons** (alkanes, alkenes, aromatics) feel only weak London dispersion forces → **lowest boiling points**, insoluble in water ("oil and water don't mix").

> **Try It Yourself (3 mins):** Pull out the five everyday ingredient names you wrote down in Section 1 and match their endings (`-ol`, `-one`, `-ate`, `-ic acid`, `-amine`, `-ene`) against Figure 2. Then look at **vanillin** (vanilla extract), which has a benzene ring carrying an $\ce{-OH}$, an $\ce{-OCH3}$, and a $\ce{-CHO}$ group: name all four functional groups in vanillin!

---

### 5. IUPAC Naming Basics Without Losing Your Mind

Organic chemistry has two naming dialects. **Common (trivial) names** are short, historical nicknames chemists actually use out loud—*acetone*, *acetic acid*, *toluene*, *aspirin*, *chloroform*. **IUPAC systematic names** (maintained by the International Union of Pure and Applied Chemistry) are unambiguous blueprints: hand an IUPAC name to any chemist on Earth, and they can draw the exact same molecule without ever seeing a picture.

You do *not* need to memorize obscure bicyclic spiro-nomenclature to be Pro Enough. Master the clean 4-step IUPAC recipe and you can decode 95% of names on bottles, papers, and exams.

#### The 10 Carbon Chain Roots

| Carbons | Root | Alkane Name | Substituent Name |
| :---: | :--- | :--- | :--- |
| 1 | `meth-` | methane | methyl |
| 2 | `eth-` | ethane | ethyl |
| 3 | `prop-` | propane | propyl |
| 4 | `but-` | butane | butyl |
| 5 | `pent-` | pentane | pentyl |
| 6 | `hex-` | hexane | hexyl |
| 7 | `hept-` | heptane | heptyl |
| 8 | `oct-` | octane | octyl |
| 9 | `non-` | nonane | nonyl |
| 10 | `dec-` | decane | decyl |

*(Easy mnemonic for the weird first four—`meth, eth, prop, but`: **"Monkeys Eat Peeled Bananas."** After 4, it's just ordinary Greek geometry: pentagon, hexagon, heptagon, octagon.)*

#### The 4-Step IUPAC Recipe

Every systematic name follows the same template: **`[Stereochemistry] + [Substituents with Locants] + [Parent Chain] + [Unsaturation (-an/-en/-yn)] + [Principal Functional Group Suffix]`**.

1. **Find the parent chain:** Pick the longest continuous carbon chain that contains the **highest-priority functional group** (rough priority order: carboxylic acid > ester > amide > aldehyde > ketone > alcohol > amine > alkene/alkyne > alkane/halide/ether). If it's a ring, prefix with `cyclo-`.
2. **Number the chain:** Start from the end that gives the **principal functional group** the lowest possible number (locant). If there's no high-priority group, give the first substituent (branch or double bond) the lowest number.
3. **Name and locate substituents:** Identify branches (`methyl`, `ethyl`, `isopropyl`, `tert-butyl`), halogens (`fluoro`, `chloro`, `bromo`, `iodo`), or lower-priority groups (`hydroxy-` for $\ce{-OH}$, `amino-` for $\ce{-NH2}$, `oxo-` for $\ce{=O}$). Use `di-`, `tri-`, `tetra-` when identical groups repeat.
4. **Assemble alphabetically:** List substituents in **alphabetical order** (ignoring multiplying prefixes like `di-`/`tri-` and italicized `sec-`/`tert-`, *but* keeping `iso-` and `cyclo-`!). Separate numbers from numbers with commas, and numbers from words with hyphens.

#### Worked Example: Naming $\ce{CH3-CH(Br)-CH2-CH(CH3)-CH2-OH}$

1. **Parent chain:** Highest-priority group is the alcohol ($\ce{-OH}$). The longest chain containing that $\ce{C-OH}$ carbon has **5 carbons** → `pent-` + `-an-` + `-ol` = `pentanol`.
2. **Numbering:** Start at the right end so the alcohol carbon gets C1 (not C5!):
    - C1: $\ce{-CH2-OH}$
    - C2: $\ce{-CH(CH3)-}$ → `2-methyl`
    - C3: $\ce{-CH2-}$
    - C4: $\ce{-CH(Br)-}$ → `4-bromo`
    - C5: $\ce{-CH3}$
3. **Alphabetize:** `bromo` comes before `methyl`.
4. **Assemble:** **4-bromo-2-methylpentan-1-ol** (also written **4-bromo-2-methyl-1-pentanol**).

Notice how readable it is backward, too! Read `4-bromo-2-methylpentan-1-ol` from right to left: draw a 5-carbon zigzag (`pentan`), stick an `-OH` on C1 (`-1-ol`), a methyl on C2, and a bromine on C4. Done in five seconds.

> **Try It Yourself (4 mins):**
> 1. Draw the skeletal structure of **3-ethyl-2-methylhexane** and **4-chloropent-2-ene** (don't worry about *cis*/*trans* yet).
> 2. Give the IUPAC name of $\ce{CH3-CH2-C(=O)-CH(CH3)-CH3}$.

---

### 6. Resonance & Electron Delocalization: Organic Chemistry's #1 Secret Weapon

If you only absorb *one* concept from Part 1, make it this one. **Resonance** is the reason carboxylic acids are sour, the reason benzene refuses to fall apart, the reason proteins hold rigid flat peptide links, and the reason half the reactions in this book favor one product over another.

Here is the problem resonance solves: our flat Lewis drawings force us to park electrons either *strictly between two atoms* (a bond) or *strictly on one atom* (a lone pair). Real electrons don't care about our drawing limitations—they are quantum waves *(see The "Pro Enough" Guide to Quantum Mechanics)* that happily smear out over three, four, or six atoms whenever adjacent $p$ orbitals overlap.

**Critical mental model:** A molecule with resonance is **NOT** flipping back and forth between two structures like a light switch. The classic analogy is a **rhinoceros**: if you had never seen one, someone might describe it as a blend of a dragon and a unicorn. A rhino is not a dragon on Mondays and a unicorn on Tuesdays—it is a single real animal all the time! Likewise, individual **resonance contributors** (connected by a double-headed arrow $\longleftrightarrow$) are imperfect sketches of one single, unchanging real molecule called the **resonance hybrid**.

![Resonance contributors, curved arrows, and true resonance hybrids for the carboxylate anion and the allylic carbocation](figures/fig03_resonance_hybrid.svg)
*Figure 3. Resonance delocalizes charge across multiple atoms. In a carboxylate anion, both C–O bonds are identical 1.5-order bonds (1.26 Å), each oxygen carrying half a negative charge. In an allylic carbocation, the positive charge spreads over both terminal carbons.*

#### The Two Unbreakable Rules of Resonance Curved Arrows

When you draw curved arrows to generate a new resonance structure:

1. **Never move atoms, and never break a single ($\sigma$) bond.** Resonance *only* moves $\pi$ electrons and lone pairs. The carbon–hydrogen skeleton stays completely frozen.
2. **Never violate the octet rule for Row-2 elements ($\ce{C, N, O, F}$).** Carbon can have 6 electrons (a carbocation) or 8 electrons, *never* 10. If you push a lone pair into a bond to a carbon that already has 4 bonds, you **must** simultaneously push a $\pi$ bond away from that carbon (just like the two synchronized blue arrows in Figure 3A!).

#### Five Resonance Patterns That Cover 99% of Organic Chemistry

Train your eyes to spot these five motifs immediately:

1. **Allylic lone pair:** A lone pair one atom away from a $\pi$ bond (like the carboxylate in Figure 3A, or an amide $\ce{O=C-NH2}$). Push the lone pair in to make a $\pi$ bond, and push the old $\pi$ bond onto the far atom.
2. **Allylic carbocation:** A positive charge (empty $p$ orbital) next to a $\pi$ bond (Figure 3B). Swing the $\pi$ bond over to fill the empty orbital; the `+` jumps two atoms away.
3. **Lone pair adjacent to a carbocation:** Push the lone pair in to form a $\pi$ bond (e.g., $\ce{CH3-O-CH2+} \longleftrightarrow \ce{CH3-O+=CH2}$). Even though oxygen gets a `+` charge, **every atom now has a full octet**—making this the *major* contributor!
4. **$\pi$ bond between two atoms of different electronegativity:** Push the $\pi$ electrons onto the more electronegative atom ($\ce{C=O} \longleftrightarrow \ce{C+-O-}$). This explains why carbonyl carbons are always electrophilic ($\delta+$)!
5. **Conjugated $\pi$ bonds in a ring (benzene):** Three alternating double bonds rotate cleanly around the ring, making all six C–C bonds identical.

#### Which Contributor Matters Most?

Not all resonance structures contribute equally to the true hybrid. Rank them in order:

1. **Complete octets win** (more covalent bonds, fewer atoms with incomplete octets).
2. **Minimal formal charges win** (neutral beats separated `+`/`−` charges).
3. **Negative charge on the more electronegative atom wins** ($\ce{O-}$ beats $\ce{N-}$ beats $\ce{C-}$).

> [!TIP]
> **Why amides are flat and unreactive:** In an amide ($\ce{R-C(=O)-NH2}$), nitrogen's lone pair delocalizes into the carbonyl oxygen ($\ce{R-C(O-)=NH2+}$). Because of that resonance, nitrogen actually re-hybridizes from $sp^3$ to **$sp^2$** so its lone pair sits in a $p$ orbital aligned with the $\ce{C=O}$ $\pi$ bond! That partial double bond locks the peptide links in every protein in your body into crisp, planar sheets.

> **Try It Yourself (4 mins):**
> 1. Draw the two resonance contributors of an **enolate anion**, $\ce{CH2=CH-O-}$ ↔ $\ce{^{-}CH2-CH=O}$, using curved arrows. Which contributor is the major one, and why?
> 2. Why is it **illegal** to push the lone pair of methanol's oxygen ($\ce{CH3-OH}$) into the $\ce{C-O}$ bond to form $\ce{CH3=OH+}$?

---

### 7. Organic Acid-Base Intuition: The ARIO Rule

Acid-base reactions are the fastest, most common reactions in all of organic chemistry—and the gateway to predicting almost every other reaction. Remember Brønsted-Lowry acids (proton $\ce{H+}$ donors) and bases (proton acceptors) from *The "Pro Enough" Guide to Chemistry*:

$$\ce{HA + B- <=> A- + HB}$$

In organic chemistry, we measure acid strength with **$\text{p}K_a = -\log_{10}(K_a)$**. **Lower $\text{p}K_a$ = stronger acid.** Each single unit of $\text{p}K_a$ is a **10×** jump in acidity—so acetic acid ($\text{p}K_a \approx 4.8$) is roughly $10^{11}$ times (100 *billion* times!) more acidic than ethanol ($\text{p}K_a \approx 16$).

#### Predicting Equilibrium Direction in 5 Seconds

**Equilibrium always favors the side with the WEAKER acid (the HIGHER $\text{p}K_a$).**

Let's test whether sodium hydroxide ($\ce{NaOH}$) can deprotonate acetic acid ($\ce{CH3COOH}$):

- Acid on the left: acetic acid, $\text{p}K_a \approx 4.8$.
- Conjugate acid formed on the right: water ($\ce{H2O}$), $\text{p}K_a \approx 15.7$.
- Difference: $\Delta \text{p}K_a = 15.7 - 4.8 = 10.9$, meaning $K_{\text{eq}} \approx 10^{10.9}$—essentially 100% products!

Now try sodium hydroxide on an ordinary alkyne ($\ce{R-C#C-H}$, $\text{p}K_a \approx 25$):

- Acid on the left: $\text{p}K_a \approx 25$; water on the right: $\text{p}K_a \approx 15.7$.
- Water is the *stronger* acid, so equilibrium sits $10^{9}$ to the left—$\ce{NaOH}$ **cannot** deprotonate a terminal alkyne! You need a much stronger base like sodium amide ($\ce{NaNH2}$, whose conjugate acid $\ce{NH3}$ has $\text{p}K_a \approx 38 > 25$).

#### The ARIO Rule: Comparing Acidity Without a Table

What if you don't have a $\text{p}K_a$ table? Here is the secret: **an acid $\ce{H-A}$ is strong if its conjugate base $\ce{A-}$ is stable and happy carrying the negative charge.** To decide which conjugate base is more stable, walk down the **ARIO** priority ladder from top to bottom:

1. **A — Atom:** Which atom holds the negative charge?
    - **Across a row** (left → right, e.g., $\ce{C} \to \ce{N} \to \ce{O} \to \ce{F}$): **Electronegativity wins.** Oxygen holds a negative charge far better than carbon, so $\ce{H2O}$ ($\text{p}K_a\ 15.7$) crushes $\ce{NH3}$ ($\text{p}K_a\ 38$) and $\ce{CH4}$ ($\text{p}K_a\ 50$).
    - **Down a column** (top → bottom, e.g., $\ce{F} \to \ce{Cl} \to \ce{Br} \to \ce{I}$, or $\ce{O} \to \ce{S}$): **Atomic size (polarizability) wins!** Even though fluorine is more electronegative, iodide ($\ce{I-}$) spreads that single negative charge over a huge electron cloud. That's why $\ce{HI}$ ($\text{p}K_a\ {-10}$) is vastly stronger than $\ce{HF}$ ($\text{p}K_a\ 3.2$), and thiols ($\ce{R-SH}$, $\text{p}K_a \approx 10$) are stronger acids than alcohols ($\ce{R-OH}$, $\text{p}K_a \approx 16$).
2. **R — Resonance:** Can the negative charge spread across multiple atoms?
    - Compare ethanol ($\ce{CH3CH2O-}$, charge trapped on one oxygen, $\text{p}K_a\ 16$) against acetic acid ($\ce{CH3COO-}$, charge shared equally across *two* oxygens as in Figure 3A, $\text{p}K_a\ 4.8$). Resonance alone buys you 11 $\text{p}K_a$ units!
3. **I — Induction:** Are nearby electronegative atoms (like $\ce{F}$ or $\ce{Cl}$) pulling electron density away through $\sigma$ bonds?
    - Compare acetic acid ($\ce{CH3COOH}$, $\text{p}K_a\ 4.8$) vs. trifluoroacetic acid ($\ce{CF3COOH}$, $\text{p}K_a\ 0.2$). Three fluorines pull electron density inductively through the $\sigma$ skeleton, stabilizing the anion. Distance matters: the inductive effect fades sharply after 3–4 bonds.
4. **O — Orbital:** What hybrid orbital holds the lone pair?
    - More $s$-character holds electrons closer to the positively charged nucleus, stabilizing a negative charge: **$sp$ ($50\%$ $s$) > $sp^2$ ($33\%$ $s$) > $sp^3$ ($25\%$ $s$)**.
    - That's why alkynes ($\ce{HC#CH}$, $\text{p}K_a\ 25$) are dramatically more acidic than alkenes ($\ce{CH2=CH2}$, $\text{p}K_a\ 44$) and alkanes ($\ce{CH3CH3}$, $\text{p}K_a\ 50$)!

#### The 8-Anchor $\text{p}K_a$ Ladder (Memorize Just These Eight!)

| Functional Group / Molecule | Approximate $\text{p}K_a$ | Practical Memory Hook |
| :--- | :---: | :--- |
| Strong mineral acids ($\ce{HCl, H2SO4, HBr, HI}$) | $-7$ to $-10$ | Completely ionized; great leaving groups |
| Protonated carbonyl / alcohol ($\ce{ROH2+}$) | $-2$ | Acid catalysis makes $\ce{OH}$ leave |
| Carboxylic acid ($\ce{RCOOH}$) | **5** | Vinegar ($\approx 4.8$); dissolved by $\ce{NaHCO3}$ |
| Protonated amine ($\ce{RNH3+}$) / Phenol ($\ce{PhOH}$) | **10** | Borderline weak acids; phenolic $\ce{OH}$ |
| Water / Alcohol ($\ce{H2O, ROH}$) | **16** | Neutral baseline ($\ce{H2O}$ is $15.7$) |
| Ketone / Aldehyde $\alpha$-$\ce{H}$ ($\ce{RCOCH3}$) | **20** | Enolate formation with strong bases |
| Terminal alkyne ($\ce{RC#CH}$) | **25** | Needs $\ce{NaNH2}$ to deprotonate |
| Amine ($\ce{RNH2}$) / Alkane ($\ce{RH}$) | **38** / **50** | Extremely weak acids → their anions are *superbases* |

> **Try It Yourself (4 mins):** Using **ARIO** (no cheating with the table!), rank each pair from **more acidic** to **less acidic** and state which ARIO factor decided it:
>
> 1. $\ce{CH3CH2OH}$ vs. $\ce{CH3CH2SH}$
> 2. $\ce{CH3COOH}$ vs. $\ce{Cl3CCOOH}$ (trichloroacetic acid)
> 3. $\ce{CH3-C(=O)-CH3}$ (acetone, $\alpha$-proton) vs. $\ce{CH3-CH2-CH3}$ (propane)
> 4. Will sodium bicarbonate ($\ce{NaHCO3}$, conjugate acid $\ce{H2CO3}$, $\text{p}K_a \approx 6.4$) deprotonate a carboxylic acid ($\text{p}K_a \approx 5$) or an alcohol ($\text{p}K_a \approx 16$)?

---

## Part 2: Shape in 3D — Conformations & Stereochemistry

### 8. Conformations & Newman Projections

Draw butane ($\ce{CH3-CH2-CH2-CH3}$) on paper and it looks like a stiff, flat W-shaped wire. In reality, molecules live in three dimensions, and every single $\sigma$ bond spins millions of times per second at room temperature. The different 3D arrangements a single molecule adopts *just by twisting around single bonds* (without breaking any bonds!) are called **conformations** (or **conformers**).

Not all twists cost the same energy. Think of two ceiling fans stacked close together on the same pole: when the blades line up right behind each other, they crowd the same space; when the blades sit neatly in the gaps between each other, everybody relaxes.

#### Looking Down the Barrel: Newman Projections

To see rotational crowding clearly, Melvin Newman invented a brilliant camera angle in 1952: look straight down the axis of one $\ce{C-C}$ bond!

- The **front carbon** is drawn as a dot where three bonds radiate outward at $120^\circ$ (like a Y or an upside-down Y).
- The **back carbon** is drawn as a large circle behind the dot, with its three bonds poking out from the rim of the circle.
- The angle between a bond on the front carbon and a bond on the back carbon is the **dihedral (torsional) angle**.

Let's rotate around the central C2–C3 bond of **butane** and track both its Newman projections and its potential energy:

![Newman projections and rotational potential energy curve of butane across 360 degrees](figures/fig04_newman_butane.svg)
*Figure 4. Rotating the central C2–C3 bond of butane creates four distinct conformations. Anti (180°) puts the bulky methyl groups as far apart as possible; totally eclipsed (0°) slams them straight into each other.*

#### Torsional Strain vs. Steric Strain

Notice *why* the peaks in Figure 4 are higher than the valleys—there are two distinct physical penalties at work:

1. **Torsional strain:** Even in plain ethane ($\ce{CH3-CH3}$), where every substituent is a tiny hydrogen atom, the **eclipsed** conformation ($0^\circ$ dihedral) sits $12\ \text{kJ/mol}$ higher in energy than the **staggered** conformation ($60^\circ$ dihedral). Lining up adjacent bonding electron clouds causes electronic repulsion (and prevents stabilizing orbital overlap called *hyperconjugation*). Each eclipsed $\ce{H-H}$ pair costs about $4\ \text{kJ/mol}$.
2. **Steric strain (van der Waals repulsion):** When two bulky groups like $\ce{-CH3}$ crowd into the same 3D space, their outer electron clouds bump elbows like passengers fighting over a middle-seat armrest.
    - In **anti** butane ($180^\circ$): staggered bonds + methyls on opposite sides → **$0\ \text{kJ/mol}$** (the thermodynamic winner!).
    - In **gauche** butane ($60^\circ$): bonds are nicely staggered (zero torsional strain), *but* the two methyl groups sit only $60^\circ$ apart, brushing electron clouds for **$3.8\ \text{kJ/mol}$** of steric strain.
    - In **eclipsed** butane ($120^\circ$): one $\ce{H-H}$ eclipse ($4$) + two $\ce{H-CH3}$ eclipses ($2 \times 6$) = **$16\ \text{kJ/mol}$**.
    - In **totally eclipsed** butane ($0^\circ$): two $\ce{H-H}$ eclipses ($8$) + one brutal $\ce{CH3-CH3}$ head-on clash ($11$) = **$19\ \text{kJ/mol}$**.

At room temperature ($25^\circ\text{C}$), thermal energy is easily enough to clear a $19\ \text{kJ/mol}$ barrier billions of times per second, so butane spins rapidly—yet at any instant, roughly 70% of butane molecules are chilling in the low-energy *anti* conformation and ~30% in the two *gauche* valleys.

> **Try It Yourself (4 mins):** Look down the C2–C3 bond of **2-methylbutane** ($\ce{(CH3)2CH-CH2CH3}$). The front carbon (C2) carries two $\ce{-CH3}$ groups and one $\ce{-H}$; the back carbon (C3) carries one $\ce{-CH3}$ and two $\ce{-H}$'s. Sketch (or describe) the **lowest-energy staggered conformation**: how many *gauche* $\ce{CH3-CH3}$ interactions must it unavoidably have?

---

### 9. Cyclohexane Chairs & Ring Flips

Walk through nature—glucose, cholesterol, menthol, steroids, morphine, camphor—and you will see **six-membered carbon rings** everywhere. Why six, and hardly ever three or four?

Compare the internal angles of flat polygons against carbon's happy $sp^3$ tetrahedral angle ($109.5^\circ$):

- **Cyclopropane (3 carbons):** Forced into a $60^\circ$ triangle! Massive **angle strain** plus every single C–H bond is permanently eclipsed (**torsional strain**). Total ring strain $\approx 115\ \text{kJ/mol}$—a coiled molecular spring ready to pop open.
- **Cyclobutane (4 carbons):** Slightly puckered to dodge eclipsing, still $110\ \text{kJ/mol}$ of strain.
- **Cyclopentane (5 carbons):** Adopts a gently puckered "envelope" shape; very low strain ($\approx 26\ \text{kJ/mol}$).
- **Cyclohexane (6 carbons):** If cyclohexane were flat, its angles would be $120^\circ$ and all 12 C–H bonds would eclipse. Instead, it folds into a graceful 3D **chair conformation** where every single bond angle hits **$109.5^\circ$** AND every single C–H bond is perfectly **staggered**! Total ring strain: **$0\ \text{kJ/mol}$**. Nature adores perfection.

#### Axial vs. Equatorial Positions

Every carbon on a cyclohexane chair holds two bonds pointing away from the ring:

- **6 Axial bonds:** Pointing straight **up** or straight **down** like flagpoles parallel to the ring's central axis, alternating around the ring (C1 up, C2 down, C3 up, C4 down, C5 up, C6 down).
- **6 Equatorial bonds:** Pointing **outward** around the ring's "equator" into open space, alternating slightly down/up opposite their carbon's axial bond.

#### The Ring Flip: Every Axial Swaps to Equatorial

Cyclohexane isn't frozen in one chair. By bending its "headrest" carbon down and pulling its "footrest" carbon up (passing briefly through higher-energy *half-chair* and *twist-boat* shapes), the ring performs a **chair flip** (ring inversion) about $100{,}000$ times per second at room temperature.

![Cyclohexane chair-flip equilibrium for methylcyclohexane showing axial 1,3-diaxial steric clash versus favored equatorial conformation](figures/fig05_chair_flip.svg)
*Figure 5. A cyclohexane ring flip swaps every axial bond into an equatorial bond (and vice versa), while UP groups stay UP and DOWN groups stay DOWN. Methylcyclohexane spends ~95% of its time with the methyl group in the roomy equatorial position.*

Two rules about ring flips will save you endless headaches:

1. **Axial becomes equatorial, and equatorial becomes axial.** Always, on every carbon!
2. **Up stays UP, and down stays DOWN.** Look at C1 in Figure 5: on the left chair, the $\ce{-CH3}$ points *up* (axial) and the $\ce{-H}$ points *down* (equatorial). After the flip, C1's $\ce{-CH3}$ *still* points **up**—it's just **up-equatorial** now, while the $\ce{-H}$ is **down-axial**! Never accidentally invert stereochemistry during a chair flip.

#### 1,3-Diaxial Interactions & Conformational Locking

Why does methylcyclohexane favor the equatorial chair 95% to 5%? When $\ce{-CH3}$ sits **axial** on C1 (Figure 5, left), it collides directly with the two axial hydrogens pointing straight up on C3 and C5. These are **1,3-diaxial interactions** (energetically identical to two *gauche* butane clashes: $2 \times 3.8 = 7.6\ \text{kJ/mol}$).

Now imagine replacing that methyl with a gigantic ***tert*-butyl** group ($\ce{-C(CH3)3}$). An axial *tert*-butyl suffers a brutal **$20+\ \text{kJ/mol}$** 1,3-diaxial penalty—forcing **> 99.9%** of the molecules to keep *tert*-butyl equatorial! Chemists call *tert*-butyl a **conformational lock** because it essentially freezes the ring in one chair, a critical trick when we get to E2 eliminations in Section 15.

> [!TIP]
> **How to draw a gorgeous chair in 3 seconds:** Draw two slightly offset parallel slanted lines (`/` and `/`, slanted slightly apart), connect their right ends into a V pointing right (`>`), and connect their left ends into an inverted V pointing left (`<`). Every chair consists of **three pairs of parallel lines**. And to draw axial bonds: if a vertex points UP like a mountain peak, draw its axial bond straight UP; if a vertex points DOWN like a valley, draw its axial bond straight DOWN!

> **Try It Yourself (4 mins):** Consider ***cis*-1,4-dimethylcyclohexane** (both methyl groups are **UP** on C1 and C4) versus ***trans*-1,4-dimethylcyclohexane** (C1 methyl **UP**, C4 methyl **DOWN**).
> 1. In the *trans* isomer, can **both** methyl groups sit equatorial at the same time?
> 2. In the *cis* isomer, what happens to the two methyl groups (axial vs. equatorial) before and after a ring flip? Which isomer (*cis* or *trans*) is more stable overall?

---

### 10. Chirality, Stereocenters & the Cahn-Ingold-Prelog ($R/S$) Rules

Hold your left hand up to a mirror. The reflection looks like your right hand—same thumb, same four fingers, same connections. Now try to slide your left hand neatly into a right-handed glove. It won't fit! Your hands are **non-superimposable mirror images**, a property chemists call **chirality** (from the Greek *cheir*, meaning "hand").

Molecules can be handed too. The most common cause of chirality in organic chemistry is a **chiral center** (also called an **asymmetric carbon** or **tetrahedral stereocenter**): an $sp^3$ carbon attached to **four different groups**. Swap any two groups on that carbon and you turn a left-handed molecule into its right-handed mirror image—a **brand-new compound** called its **enantiomer**.

#### Wedges and Dashes: Drawing 3D on Flat Paper

Because tetrahedral carbons stick out of the page, organic chemists use three line styles:

- **Plain solid line (`—`):** Bond lies flat *in* the plane of the page.
- **Bold solid wedge (`▶`):** Bond juts **out toward you** (like a nose coming off the paper).
- **Hashed / dashed wedge (`┆`):** Bond recedes **away from you** behind the page.

#### Naming Handedness: The Cahn-Ingold-Prelog ($R/S$) System

You can't just call a molecule "the lefty one," because rotating it on the table changes which side a group appears on. In 1956, Robert Cahn, Christopher Ingold, and Vladimir Prelog created the **CIP ($R/S$) system**—a rock-solid, orientation-independent algorithm for labeling any chiral center **$R$** (*rectus*, Latin for "right/clockwise") or **$S$** (*sinister*, Latin for "left/counterclockwise").

![Mirror-image enantiomers of (R)-2-butanol and (S)-2-butanol showing wedges, dashes, CIP priorities 1 to 4, and clockwise vs counterclockwise rotation](figures/fig06_chirality_rs.svg)
*Figure 6. Assigning $(R)$ and $(S)$ configurations to the two mirror-image enantiomers of 2-butanol. With lowest-priority group #4 (hydrogen) pointing away on a dash, tracing 1 → 2 → 3 clockwise gives (R) and counterclockwise gives (S).*

#### The 3-Step CIP Algorithm

1. **Assign priorities 1 (highest) to 4 (lowest) by atomic number ($Z$) of the atoms directly bonded to the stereocenter:**
    - Higher atomic number wins immediately: $\ce{I (53) > Br (35) > Cl (17) > S (16) > F (9) > O (8) > N (7) > C (6) > H (1)}$.
    - **Tie-breaker:** If two attached atoms are the same (like the two carbons in $\ce{-CH2CH3}$ vs. $\ce{-CH3}$ in Figure 6), list the three other atoms bonded to each tied carbon from highest $Z$ to lowest, and compare at the **first point of difference**:
        - Ethyl ($\ce{-CH2CH3}$) carbon is bonded to `(C, H, H)`.
        - Methyl ($\ce{-CH3}$) carbon is bonded to `(H, H, H)`.
        - First difference: `C` beats `H`, so ethyl gets **#2** and methyl gets **#3**!
    - **Multiple bonds count as multiple single bonds:** A $\ce{C=O}$ carbon counts as bonded to two oxygens `(O, O, ...)`, and a $\ce{C#N}$ carbon counts as bonded to three nitrogens `(N, N, N)`.
2. **Put priority #4 in the back (on a dashed bond):** Picture grabbing the C–4 bond like the steering column of a car so #4 points away from your eyes.
3. **Trace an arc from 1 → 2 → 3:**
    - **Clockwise = $(R)$**
    - **Counterclockwise = $(S)$**

> [!TIP]
> **Two lifesaving shortcuts when #4 isn't on a dash:**
> - **If #4 is on a BOLD WEDGE (pointing straight at you):** Do *not* hurt your neck trying to mentally spin the molecule! Just trace 1 → 2 → 3 as drawn, and **flip your answer** (clockwise becomes **$S$**, counterclockwise becomes **$R$**).
> - **If #4 is on an in-plane solid line:** Do a single **legal swap** of #4 with whatever group IS on the dashed bond, read $R$ or $S$, and then **flip your answer** (since swapping any two groups always inverts a stereocenter!).

> **Try It Yourself (4 mins):**
> 1. Rank these four substituents from CIP priority **1** (highest) to **4** (lowest): $\ce{-CH2OH}$, $\ce{-CHO}$ (aldehyde), $\ce{-CH2CH3}$, $\ce{-NH2}$.
> 2. Look at the amino acid **L-alanine**, whose central carbon is attached to $\ce{-NH2}$ (in-plane up), $\ce{-COOH}$ (in-plane lower-left), $\ce{-CH3}$ (bold wedge lower-right), and $\ce{-H}$ (dashed back). Assign its CIP configuration—is natural L-alanine $(R)$ or $(S)$?

---

### 11. Enantiomers, Diastereomers, Meso Compounds & Alkene $E/Z$

Once a molecule has **more than one** stereocenter, the stereochemical family tree gets really interesting. For a molecule with $n$ stereocenters, the maximum possible number of stereoisomers is **$2^n$**.

Let's map out how *any* two isomers relate to each other:

```mermaid
flowchart TD
    Start["Same Molecular Formula"] --> Const{"Same atom-to-atom connectivity?"}
    Const -- "No" --> CI["Constitutional Isomers (different bonds)"]
    Const -- "Yes" --> Stereo["Stereoisomers (same bonds, different 3D)"]
    Stereo --> Mirror{"Non-superimposable mirror images?"}
    Mirror -- "Yes" --> Enant["Enantiomers (every R/S flipped)"]
    Mirror -- "No" --> Ident{"Superimposable / internal mirror plane?"}
    Ident -- "Yes" --> Meso["Identical or Meso Compound (achiral)"]
    Ident -- "No" --> Diast["Diastereomers (partial R/S flip or cis/trans)"]
```

#### Enantiomers vs. Diastereomers: Why Biology Cares So Deeply

- **Enantiomers** are exact mirror images—*every* stereocenter flips (`(R,R)` ↔ `(S,S)` or `(R,S)` ↔ `(S,R)`). Because every interatomic distance inside two enantiomers is identical, they have the **exact same melting point, boiling point, density, solubility in ordinary solvents, IR spectrum, and NMR spectrum**.
    - **Wait—so why do they matter?** Because **your body is chiral!** Every enzyme, smell receptor, and drug binding pocket in your cells is built from chiral L-amino acids—like a right-handed glove.
    - **$(R)$-(-)-Carvone** fits your olfactory receptors to smell unmistakably like **spearmint**; its exact mirror image **$(S)$-(+)-carvone** smells like **caraway seeds / rye bread**!
    - **$(S)$-Ibuprofen** relieves pain and inflammation; **$(R)$-ibuprofen** is mostly inactive (though a clever human enzyme slowly converts $(R)$ into $(S)$ in your liver!).
    - **Thalidomide (1950s–1960s tragedy):** Prescribed for morning sickness as a 50:50 mixture of both enantiomers, $(R)$-thalidomide acted as a sedative while $(S)$-thalidomide caused catastrophic birth defects (and worse, the two enantiomers interconvert inside the body). That tragedy permanently reshaped pharmaceutical regulation worldwide: today, every chiral drug must have both enantiomers rigorously tested.
- **Diastereomers** are stereoisomers that are **NOT mirror images**—for example, `(2R, 3R)` versus `(2R, 3S)` (one center flipped, the other stayed the same), or *cis* vs. *trans* alkenes. Because their 3D shapes and internal distances actually differ, diastereomers have **different melting points, boiling points, solubilities, and spectra**—so you can separate them with ordinary recrystallization or chromatography!

#### Meso Compounds: The Symmetry Plot Twist

Can a molecule contain two chiral centers and still be **achiral** (superimposable on its own mirror image)? **Yes!** Look at **(2R, 3S)-tartaric acid** ($\ce{HOOC-CH(OH)-CH(OH)-COOH}$):

- The top half (`2R`) is the exact internal mirror image of the bottom half (`3S`).
- Slice a mirror plane right between C2 and C3: the top reflects seamlessly onto the bottom!
- Rotate its mirror image $180^\circ$ in the plane of the page and it lands atom-for-atom on top of the original molecule.

A molecule with two or more stereocenters that possesses an **internal plane of symmetry** is called a **meso compound**. Tartaric acid therefore has only **3 stereoisomers** instead of $2^2 = 4$: the chiral enantiomer pair `(2R,3R)` and `(2S,3S)`, plus the single achiral meso isomer `(2R,3S)`.

#### Alkene Geometry: *cis*/*trans* and the Universal $E/Z$ System

Remember from Section 2 that $\ce{C=C}$ double bonds cannot rotate freely? If *each* double-bond carbon carries two different groups, you get a pair of **diastereomers**:

- For simple disubstituted alkenes (like 2-butene), **cis** puts the matching groups on the *same* side and **trans** puts them on *opposite* sides.
- What if a double bond has *three or four* different groups (like $\ce{Br(Cl)C=CH(CH3)}$)? *cis*/*trans* becomes ambiguous! Enter the CIP **$E/Z$ system**:
    1. Look at the left double-bond carbon and pick the higher-priority group (by atomic number).
    2. Look at the right double-bond carbon and pick its higher-priority group.
    3. **Same side = $(Z)$** (German *zusammen*, "together" — memory hook: **"Z = Zame Zide!"**).
    4. **Opposite sides = $(E)$** (German *entgegen*, "opposite").

> **Try It Yourself (3 mins):**
> 1. How are `(2R, 3R)-2,3-dibromobutane` and `(2R, 3S)-2,3-dibromobutane` related (enantiomers, diastereomers, or identical)? What special type of compound is `(2R, 3S)-2,3-dibromobutane`?
> 2. Assign $(E)$ or $(Z)$ to `1-bromo-1-chloro-2-methylbut-1-ene` where the $\ce{-Br}$ on C1 and the $\ce{-CH2CH3}$ on C2 are on the **same side** of the double bond.

---

### 12. Optical Activity & Separating Mirror Images

If two enantiomers share the exact same boiling point, melting point, density, and NMR spectrum, how on Earth can a chemist tell whether a vial contains pure $(R)$-carvone, pure $(S)$-carvone, or a 50:50 mix?

#### Polarimetry: Twisting Light

Ordinary light vibrates in every direction perpendicular to its travel path. Pass it through a polarizing filter (like polarized sunglasses) and you get **plane-polarized light** vibrating in a single flat plane.

- Shine plane-polarized light through a tube filled with an **achiral** molecule (water, ethanol, meso-tartaric acid): the plane emerges untouched ($0^\circ$ rotation).
- Shine it through a pure **chiral** enantiomer: the asymmetric electron clouds interact differently with left- and right-circular components of light, **rotating the polarization plane** by a measurable angle $\alpha$!
    - Rotates clockwise (right) → **dextrorotatory, $(+)$**
    - Rotates counterclockwise (left) → **levorotatory, $(-)$**

Chemists standardize the measurement as **specific rotation**, $[\alpha]_D^{20}$, at $20^\circ\text{C}$ using the sodium D-line ($589\ \text{nm}$):

$$[\alpha]_D^{20} = \frac{\alpha_{\text{obs}}}{c \cdot l}$$

where $\alpha_{\text{obs}}$ is the observed rotation in degrees, $c$ is concentration in $\text{g/mL}$, and $l$ is the sample tube path length in decimeters ($\text{dm}$, where $1\ \text{dm} = 10\ \text{cm}$). Two enantiomers always have **equal and opposite** specific rotations—for example, $(R)$-carvone is $-62^\circ$ and $(S)$-carvone is $+62^\circ$.

> [!WARNING]
> **Never confuse $(R)/(S)$ with $(+)/(-)$!** $(R)$ and $(S)$ are pure paper naming rules based on atomic numbers. $(+)$ and $(-)$ are experimental measurements inside a polarimeter. Some $(R)$ molecules rotate light $(+)$ and others rotate it $(-)$—there is zero automatic match between them!

#### Racemic Mixtures & Enantiomeric Excess ($ee$)

A 50:50 mixture of both enantiomers is called a **racemic mixture** (or **racemate**, labeled $(\pm)$). Every clockwise rotation from a $(+)$ molecule is canceled by an equal counterclockwise rotation from a $(-)$ molecule, so a racemic mixture is **optically inactive** ($[\alpha] = 0^\circ$).

If a reaction makes an unequal blend—say, 80% $(S)$ and 20% $(R)$—we measure its purity by **enantiomeric excess ($ee$)**:

$$\%\,ee = \%\,\text{major} - \%\,\text{minor} = \frac{[\alpha]_{\text{sample}}}{[\alpha]_{\text{pure}}} \times 100\%$$

Here, $80\% - 20\% = 60\%\,ee$ (you can picture the sample as 40% racemic cancel-out plus 60% pure excess $(S)$).

#### How Do Chemists Separate Enantiomers? (Chiral Resolution)

Since enantiomers have identical boiling points and solubilities, ordinary distillation or standard column chromatography cannot separate them. To sort left gloves from right gloves, you need a **chiral hand**:

1. **Diastereomeric salt formation:** React a racemic carboxylic acid `(R)-acid + (S)-acid` with a single pure enantiomer of a natural chiral amine, say `(R)-base`. You form two salts: `[(R)-acid · (R)-base]` and `[(S)-acid · (R)-base]`. Look at those two labels—they are **diastereomers**, NOT mirror images! Now they have *different* solubilities, so one crystallizes right out of solution while the other stays dissolved. Acidify each crystal batch separately and you recover pure `(R)-acid` and pure `(S)-acid`.
2. **Chiral HPLC (High-Performance Liquid Chromatography):** Pack a chromatography column with a chiral stationary phase (often modified cellulose or amylose sugars). One enantiomer "shakes hands" more tightly with the chiral column packing and slows down, while the other elutes first—cleanly separating them into two sharp peaks.

> **Try It Yourself (3 mins):** Pure $(S)$-naproxen (the active pain reliever in Aleve) has a specific rotation $[\alpha]_D^{20} = +66^\circ$. A freshly synthesized batch measures $[\alpha]_D^{20} = +52.8^\circ$ under identical conditions.
> 1. Calculate the **enantiomeric excess ($\%\,ee$)** of the batch.
> 2. What percentage of the batch is $(S)$-naproxen, and what percentage is $(R)$-naproxen?

---

## Part 3: How Reactions Actually Happen — Curved Arrows & The Big Four

### 13. Curved-Arrow Mechanisms: Nucleophiles, Electrophiles & Leaving Groups

Here is the moment organic chemistry clicks. Instead of memorizing hundreds of disconnected reaction arrows (`A + B → C`), learn the **single universal choreography** behind almost every polar organic reaction:

> **Electron-rich attacks electron-poor.**

That's it! Every polar step is just an electron-rich donor reaching out with a pair of electrons to form a bond to an electron-poor acceptor, occasionally nudging an old bond out of the way so carbon never exceeds 4 bonds.

#### Meet the Three Cast Members

1. **Nucleophile ($\text{Nu:}$ — "nucleus-lover"):** Electron-rich donor with a lone pair or a $\pi$ bond ready to form a new bond to carbon. Examples: $\ce{HO-}$, $\ce{RO-}$, $\ce{CN-}$, $\ce{I-}$, $\ce{RS-}$, $\ce{RNH2}$, or an alkene $\ce{C=C}$ $\pi$ bond. *(A **Brønsted base** is just a nucleophile attacking a hydrogen proton $\ce{H+}$ instead of a carbon!)*
2. **Electrophile ($\text{E+}$ — "electron-lover"):** Electron-poor acceptor with a full `+` charge, an empty orbital, or a partial $\delta+$ charge because an electronegative atom is pulling electrons away. Examples: the carbon attached to a halogen ($\ce{R-\overset{\delta+}{C}H2-\overset{\delta-}{Br}}$), a carbonyl carbon ($\ce{R2\overset{\delta+}{C}=\overset{\delta-}{O}}$), or a carbocation ($\ce{R3C+}$).
3. **Leaving Group ($\text{LG}$):** The atom or group that takes the bonding electron pair and walks off the stage. **Good leaving groups are weak bases**—meaning they are totally comfortable holding a negative charge (or leaving as a neutral molecule like $\ce{H2O}$!).
    - **Great leaving groups:** $\ce{I-}$, $\ce{Br-}$, $\ce{Cl-}$, tosylate ($\ce{TsO-}$), and neutral $\ce{H2O}$ (from a protonated alcohol $\ce{R-OH2+}$).
    - **Terrible leaving groups:** $\ce{F-}$, $\ce{HO-}$, $\ce{RO-}$, $\ce{NH2-}$, $\ce{H-}$, $\ce{R-}$ (all strong bases—they refuse to leave on their own!).

#### Reading and Drawing Curved Arrows (Electron Pushing)

Curved arrows are **not** pointers showing where atoms walk. A standard double-headed curved arrow ($\curvearrowright$) tracks the motion of **two electrons** (one pair):

- **Tail of the arrow:** Always starts at an **electron source**—a lone pair, a negative charge's lone pair, or a bond.
- **Head of the arrow:** Points to where those two electrons land—either a new atom (forming a lone pair) or an electron-poor atom (forming a brand-new bond).

Almost every multi-step organic mechanism in Parts 3 and 4 is assembled from just **four LEGO-brick elementary steps**:

1. **Proton transfer** (acid-base: base grabs $\ce{H+}$, $\ce{H-A}$ bond becomes lone pair on $\ce{A-}$).
2. **Nucleophilic attack** (lone pair or $\pi$ bond forms a new bond to an electrophile).
3. **Loss of a leaving group** (a $\ce{C-LG}$ bond breaks, electrons go onto $\ce{LG}$).
4. **Carbocation rearrangement** (a hydride $\ce{H-}$ or methyl $\ce{CH3-}$ hops over to an adjacent carbon to make a more stable carbocation).

#### Carbocation Stability & Rearrangements

A **carbocation** ($\ce{R3C+}$) is an $sp^2$-hybridized, trigonal planar carbon with only 6 valence electrons and an empty $p$ orbital. Neighboring carbon groups stabilize that positive charge through **induction** and **hyperconjugation** (neighboring $\ce{C-H}$ $\sigma$ bonds lean electron density into the empty $p$ orbital). Even better: resonance with an adjacent $\pi$ bond spreads the charge across multiple carbons!

$$\text{Methyl } (\ce{CH3+}) \ll 1^\circ \ll 2^\circ < 3^\circ \approx \text{Allylic / Benzylic}$$

Because carbocations are hungry for stability, **any time a reaction forms a $2^\circ$ carbocation right next door to a $3^\circ$ or quaternary carbon, watch for a 1,2-shift!** An adjacent hydrogen (with its 2 bonding electrons—a **1,2-hydride shift**) or methyl group (**1,2-methyl shift**) slides over in one lightning-fast step to turn an unstable $2^\circ$ carbocation into a much happier $3^\circ$ (or resonance-stabilized) carbocation.

> [!TIP]
> **Spot a rearrangement in 3 seconds:** Whenever your mechanism creates a carbocation, pause and inspect every directly attached carbon. Ask: *"If I slide one H or one $\ce{CH3}$ from a neighbor into this empty orbital, does the `+` land on a MORE stable carbon ($2^\circ \to 3^\circ$, or into an allylic/benzylic spot)?"* If yes, it almost certainly rearranges! If it stays equal ($2^\circ \to 2^\circ$) or gets worse, it won't bother.

> **Try It Yourself (3 mins):**
> 1. In the reaction $\ce{CH3CH2-Br + NaCN -> CH3CH2-CN + NaBr}$, identify the **nucleophile**, the **electrophile**, the **leaving group**, and the **spectator ion**.
> 2. Suppose a reaction generates the secondary carbocation $\ce{(CH3)3C-\overset{+}{C}H-CH3}$. Can it rearrange to a more stable carbocation? Draw or write the rearranged carbocation and name the type of shift.

---

### 14. Substitution Reactions: $\text{S}_\text{N}2$ vs. $\text{S}_\text{N}1$

Nucleophilic substitution swaps one group (the leaving group $\ce{LG}$) on an $sp^3$ carbon for a new group (the nucleophile $\ce{Nu}$):

$$\ce{R-LG + Nu- -> R-Nu + LG-}$$

Simple idea—yet nature runs it in **two completely different ways**, depending on how crowded the carbon is and how eager the nucleophile is.

![Side-by-side comparison of SN2 one-step concerted backside attack with inversion versus SN1 two-step planar carbocation pathway with racemization](figures/fig07_sn2_vs_sn1.svg)
*Figure 7. Comparing $\text{S}_\text{N}2$ and $\text{S}_\text{N}1$. $\text{S}_\text{N}2$ happens in one concerted collision with 100% stereochemical inversion; $\text{S}_\text{N}1$ breaks the C–LG bond first to form a flat carbocation intermediate, giving a ~50:50 racemic mix.*

#### $\text{S}_\text{N}2$: Substitution, Nucleophilic, Bimolecular ("One-Step Backside Attack")

Think of $\text{S}_\text{N}2$ as a synchronized passing play: the nucleophile slams into the carbon from the **exact opposite side ($180^\circ$ behind)** the leaving group, pushing the leaving group off at the exact same instant the new bond forms.

- **Kinetics (why the "2"?):** Both molecules collide in the single rate-determining step, so the rate depends on *both* concentrations:
  $$\text{Rate} = k\,[\text{R–LG}][\text{Nu}^-]$$
  Double the nucleophile concentration and the reaction runs twice as fast!
- **Stereochemistry — 100% Walden Inversion:** Attacking from $180^\circ$ behind forces the other three groups on carbon to flip inside out like an umbrella caught in a gust of wind (Figure 7, left). An $(R)$ starting material cleanly turns into an $(S)$ product (assuming CIP priority order stays the same).
- **Substrate preference (steric hindrance is king!):** Because the nucleophile has to squeeze into the *back* of the carbon, bulky alkyl groups act like bouncers blocking the back door:
  $$\text{Methyl} > 1^\circ > 2^\circ \gg 3^\circ\ (\text{NO } \text{S}_\text{N}2\text{ on } 3^\circ!)$$
- **Solvent preference — Polar Aprotic:** Solvents like **DMSO** (dimethyl sulfoxide), **DMF**, **acetone**, and **acetonitrile** dissolve ionic nucleophiles *without* wrapping negatively charged nucleophiles in a tight cage of hydrogen bonds. Leaving the nucleophile "naked" makes $\text{S}_\text{N}2$ thousands of times faster!

#### $\text{S}_\text{N}1$: Substitution, Nucleophilic, Unimolecular ("Leave First, Attack Later")

What if the carbon is tertiary ($3^\circ$, like *tert*-butyl bromide, $\ce{(CH3)3C-Br}$)? The backside is completely walled off by three methyl groups—$\text{S}_\text{N}2$ is dead on arrival. Instead, the molecule takes the **two-step** route:

1. **Step 1 (Slow, Rate-Determining):** The leaving group simply packs up and leaves on its own, generating a **flat, $sp^2$ carbocation** intermediate (Figure 7, right).
2. **Step 2 (Fast):** Even a weak, neutral nucleophile (like water or methanol—a process called **solvolysis**) eagerly attacks the empty $p$ orbital of the carbocation, followed by a quick deprotonation if the nucleophile was neutral.

- **Kinetics (why the "1"?):** The nucleophile sits on the sidelines during the slow Step 1, so it doesn't even appear in the rate law:
  $$\text{Rate} = k\,[\text{R–LG}]$$
  Adding ten times more nucleophile does *nothing* to the speed!
- **Stereochemistry — Racemization:** Because the carbocation intermediate is completely flat, the nucleophile attacks equally from the top face (50%) and the bottom face (50%), scrambling a single chiral starting material into a **~50:50 racemic mixture** of $(R)$ and $(S)$ products.
- **Substrate preference (carbocation stability is king!):** Exact opposite of $\text{S}_\text{N}2$:
  $$3^\circ \approx \text{Allylic / Benzylic} > 2^\circ \gg 1^\circ, \text{Methyl}\ (\text{NO } \text{S}_\text{N}1\text{ on simple } 1^\circ\text{!})$$
- **Solvent preference — Polar Protic:** Hydrogen-bonding solvents (**water, methanol, ethanol, acetic acid**) stabilize *both* the newly formed carbocation and the departing anionic leaving group, lowering the giant TS1 energy barrier.
- **Watch out:** Because $\text{S}_\text{N}1$ forms a real carbocation, **1,2-hydride and 1,2-methyl rearrangements can happen** before the nucleophile attacks!

> **Try It Yourself (4 mins):**
> 1. You treat pure **$(R)$-2-bromobutane** with **$\ce{NaSH}$** (a great nucleophile) in **DMSO**. Does this run via $\text{S}_\text{N}2$ or $\text{S}_\text{N}1$, and what is the stereochemistry—$(R)$, $(S)$, or racemic—of the 2-butanethiol product?
> 2. Now you dissolve **2-bromo-2-methylpropane** (*tert*-butyl bromide) in **ethanol** ($\ce{CH3CH2OH}$) with no strong base added. Which substitution pathway dominates, and why does doubling the ethanol concentration barely change the rate?

---

### 15. Elimination Reactions: $\text{E}2$ vs. $\text{E}1$

Nucleophiles love attacking carbon—but remember, many nucleophiles are *also* **bases** that would happily pluck off a nearby hydrogen proton ($\ce{H+}$) instead! When a base rips off a $\beta$-hydrogen (a hydrogen on the carbon *next door* to the leaving group) and kicks out the leaving group, you form a brand-new **alkene ($\ce{C=C}$)** in an **elimination reaction**:

$$\ce{R2CH-CR2-LG + Base- -> R2C=CR2 + H-Base + LG-}$$

Just like substitution, elimination comes in a concerted bimolecular flavor (**$\text{E}2$**) and a two-step carbocation flavor (**$\text{E}1$**).

#### $\text{E}2$: Elimination, Bimolecular (Concerted One-Step)

In $\text{E}2$, three things happen in one smooth, simultaneous motion: (1) a **strong base** grabs the $\beta$-hydrogen, (2) the $\ce{C-H}$ electrons swing down to build a $\ce{C=C}$ $\pi$ bond, and (3) the leaving group gets kicked out.

- **Rate law:** $\text{Rate} = k\,[\text{R–LG}][\text{Base}]$.
- **Works on ALL substrates ($1^\circ, 2^\circ, 3^\circ$)!** Unlike $\text{S}_\text{N}2$, a strong base doesn't have to fight its way into a crowded $3^\circ$ carbon—the $\beta$-hydrogens stick right out around the perimeter, easy to grab! In fact, $3^\circ$ halides react *fastest* in $\text{E}2$ because they form more substituted, more stable alkenes.
- **Zaitsev vs. Hofmann Regioselectivity (Which alkene wins?):** Often a substrate has two *different* $\beta$-carbons with hydrogens, giving two possible alkenes:
    - **Small, unhindered strong bases** ($\ce{NaOH}$, $\ce{NaOMe}$, $\ce{NaOEt}$) easily reach interior protons and yield the **more substituted, thermodynamically more stable alkene**—known as **Zaitsev's Rule** (more carbon groups on the $\ce{C=C}$ double bond stabilize it via hyperconjugation).
    - **Big, bulky strong bases**—especially **potassium *tert*-butoxide ($t\text{-}\ce{BuOK}$)** or **DBU / LDA**—are too fat to squeeze into crowded interior hydrogens. They pluck the most accessible exterior proton instead, giving the **less substituted alkene** (**Hofmann product**)!
- **Stereochemistry — The Anti-Periplanar Rule:** For the breaking $\ce{C-H}$ bond and breaking $\ce{C-LG}$ bond to morph smoothly into a $\pi$ bond, they **must lie in the same plane pointing $180^\circ$ opposite each other** (*anti-periplanar*).
    - **Huge consequence on cyclohexane chairs:** On a cyclohexane ring, the *only* way a leaving group and a neighbor's $\beta$-H are $180^\circ$ anti-periplanar is when **BOTH are AXIAL** (one straight up, one straight down)! If a leaving group is locked equatorial by a *tert*-butyl group, $\text{E}2$ basically grinds to a halt.

#### $\text{E}1$: Elimination, Unimolecular (Two-Step Carbocation)

$\text{E}1$ shares the **exact same slow Step 1** as $\text{S}_\text{N}1$: the leaving group falls off a $3^\circ$ (or resonance-stabilized) substrate to form a carbocation! Then, instead of a weak nucleophile attacking the carbon ($\text{S}_\text{N}1$), a weak base (like the solvent $\ce{H2O}$ or $\ce{EtOH}$) plucks off a $\beta$-proton to yield the **Zaitsev** (most substituted) alkene.

- **Rate law:** $\text{Rate} = k\,[\text{R–LG}]$.
- **Classic $\text{E}1$ star:** **Acid-catalyzed dehydration of alcohols** ($\ce{R-OH}$ + concentrated $\ce{H2SO4}$ or $\ce{H3PO4}$ + **heat**). Acid protonates $\ce{-OH}$ into a great leaving group ($\ce{-OH2+}$), water leaves to make a carbocation, and heat tilts the thermodynamics strongly toward elimination (because turning 1 molecule into 2 molecules increases entropy, $\Delta S > 0$, making $-T\Delta S$ more favorable at higher $T$!).
- **Competition:** In neutral polar protic solvents with $3^\circ$ alkyl halides, $\text{S}_\text{N}1$ and $\text{E}1$ happen side by side—heating shifts the mix toward $\text{E}1$, while keeping it cool favors $\text{S}_\text{N}1$.

> **Try It Yourself (4 mins):** You react **2-bromo-2-methylbutane** with two different bases:
>
> 1. Sodium ethoxide ($\ce{NaOEt}$) in ethanol.
> 2. Potassium *tert*-butoxide ($t\text{-}\ce{BuOK}$) in *tert*-butanol.
>
> Draw or name the **major alkene product** in each case (2-methylbut-2-ene vs. 2-methylbut-1-ene), and identify which follows Zaitsev's rule and which gives the Hofmann product.

---

### 16. The Great $\text{S}_\text{N}2 / \text{S}_\text{N}1 / \text{E}2 / \text{E}1$ Decision Framework

Every organic chemistry student eventually stares at an alkyl halide plus a reagent and thinks: *"Wait—is this $\text{S}_\text{N}2$, $\text{S}_\text{N}1$, $\text{E}2$, or $\text{E}1$?!"*

Good news: you never have to guess. Just run the **4-question decision tree** in order: **(1) What is the reagent (strong vs. weak, bulky vs. small, nucleophilic vs. basic)? (2) What is the substrate ($1^\circ$, $2^\circ$, or $3^\circ$)? (3) What is the solvent? (4) Is there heat?**

```mermaid
flowchart LR
    Start["Alkyl Halide / Tosylate"] --> R1{"Reagent Type?"}
    R1 -- "Weak Nu & Base (H2O, ROH)" --> S_weak{"Substrate?"}
    S_weak -- "3° / Allylic / Benzylic" --> SN1E1["SN1 + E1 (Heat -> E1)"]
    S_weak -- "Methyl / 1°" --> NR["No reaction"]
    R1 -- "Strong Nu, Weak Base (I-, CN-, RS-)" --> S_nu{"Substrate?"}
    S_nu -- "Methyl, 1°, or 2°" --> SN2["SN2 (Inversion)"]
    S_nu -- "3°" --> NR2["No SN2 (too crowded)"]
    R1 -- "Strong Base (HO-, RO-, t-BuO-)" --> S_base{"Substrate & Bulk?"}
    S_base -- "1° + Small Base" --> SN2_maj["SN2 major"]
    S_base -- "1° + Bulky Base" --> E2_hof["E2 (Hofmann)"]
    S_base -- "2° or 3°" --> E2_maj["E2 (Zaitsev or Hofmann)"]
```

#### Memorize the Four Reagent Archetypes (Everything Falls Into Place)

| Archetype | Typical Examples | Personality |
| :--- | :--- | :--- |
| **1. Strong Nucleophile, Weak Base** | $\ce{NaI, NaBr, NaCN, NaN3, NaSH, RS-}$, $\ce{RCOO-}$ | Only wants carbon → **$\text{S}_\text{N}2$** on methyl/$1^\circ$/$2^\circ$! |
| **2. Strong Unhindered Base & Strong Nu** | $\ce{NaOH, NaOMe, NaOEt}$ | **$\text{S}_\text{N}2$** on $1^\circ$ (fast backside!); **$\text{E}2$** wins on $2^\circ$ and $3^\circ$ (especially with heat). |
| **3. Strong Bulky Base (Poor Nu)** | $t\text{-}\ce{BuOK}$, LDA, DBU, DBN | Too fat for $\text{S}_\text{N}2$ → **$\text{E}2$** on $1^\circ, 2^\circ, 3^\circ$ (Hofmann product!). |
| **4. Weak Nucleophile & Weak Base** | $\ce{H2O, MeOH, EtOH, AcOH}$ | Waits passively for leaving group to leave → **$\text{S}_\text{N}1$ / $\text{E}1$** on $3^\circ$, allylic, benzylic. |

> [!TIP]
> **Why polarizability makes $\ce{RS-}$ and $\ce{I-}$ awesome nucleophiles yet lousy bases:** Big, squishy atoms (Row 3+ like sulfur and iodine) have large, soft electron clouds that start forming a bond to carbon from far away, making them blazing-fast $\text{S}_\text{N}2$ nucleophiles—yet they are super-weak bases (remember ARIO's *Atom* size rule!), so they almost never trigger $\text{E}2$ elimination.

> **Try It Yourself (4 mins):** Predict the **major mechanism ($\text{S}_\text{N}2$, $\text{S}_\text{N}1$, $\text{E}2$, or $\text{E}1$)** and **major product** for each reaction:
>
> 1. 1-bromopentane + $\ce{NaCN}$ in DMF
> 2. 1-bromopentane + $t\text{-}\ce{BuOK}$ in $t\text{-}\ce{BuOH}$
> 3. 2-bromopropane + $\ce{NaOEt}$ in ethanol (heated)
> 4. 2-chloro-2-methylbutane in $\ce{CH3OH}$ (room temp)

---

### 17. Addition Reactions to Alkenes & Alkynes

If elimination reactions *build* $\pi$ bonds, **addition reactions** spend $\pi$ bonds to attach two new atoms across the double or triple bond! Remember Section 2: a $\pi$ bond is weaker than a $\sigma$ bond, and its exposed electron cloud hovering above and below the plane of the molecule makes an alkene a natural **nucleophile**.

Nearly every alkene addition asks just **two questions**:

1. **Regioselectivity:** If we add an unsymmetrical reagent $\ce{H-X}$ across an unsymmetrical alkene, which carbon gets the $\ce{H}$ and which gets the $\ce{X}$?
2. **Stereoselectivity:** Do the two new groups land on the **same face** (*syn* addition), **opposite faces** (*anti* addition), or a mix of both?

#### Markovnikov vs. Anti-Markovnikov (It's Just Carbocation Stability Again!)

Add $\ce{HBr}$ to propene ($\ce{CH3-CH=CH2}$). The $\pi$ bond reaches out and grabs $\ce{H+}$. Now the remaining `+` charge has two choices:

- Put $\ce{H}$ on the end carbon ($\ce{CH2} \to \ce{CH3}$) → leaves a **$2^\circ$ carbocation** on the middle carbon!
- Put $\ce{H}$ on the middle carbon → leaves an awful **$1^\circ$ carbocation** on the end carbon!

Nature overwhelmingly chooses the more stable carbocation, so $\ce{Br-}$ lands on the **more substituted carbon** (giving 2-bromopropane). That is **Markovnikov's Rule** ("the rich get richer": hydrogen goes to the carbon that already has *more* hydrogens, so the carbocation sits on the more substituted carbon).

#### Your Essential Alkene Addition Playbook

| Reaction | Reagents | Regioselectivity | Stereoselectivity | Key Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Hydrohalogenation** | $\ce{HCl, HBr, HI}$ | Markovnikov | Mix (*syn* + *anti*) | Forms carbocation → **watch for rearrangements!** |
| **Acid-Catalyzed Hydration** | $\ce{H2O}$, cat. $\ce{H2SO4}$ | Markovnikov ($\ce{-OH}$) | Mix | Carbocation → rearrangements possible |
| **Oxymercuration–Demercuration** | 1. $\ce{Hg(OAc)2, H2O}$ · 2. $\ce{NaBH4}$ | Markovnikov ($\ce{-OH}$) | Mix | **NO rearrangements!** (cyclic mercurinium ion) |
| **Hydroboration–Oxidation** | 1. $\ce{BH3\cdot THF}$ · 2. $\ce{H2O2, NaOH}$ | **Anti-Markovnikov** ($\ce{-OH}$) | ***Syn* addition** | Concerted 4-membered TS; boron picks less crowded carbon |
| **Catalytic Hydrogenation** | $\ce{H2}$, Pd/C (or Pt) | — (adds 2 H's) | ***Syn* addition** | Both H's deliver from flat metal surface |
| **Halogenation** | $\ce{Br2}$ or $\ce{Cl2}$ in $\ce{CH2Cl2}$ | — (adds 2 X's) | ***Anti* addition** | Backside attack on cyclic **bromonium ion** |
| **Epoxidation** | $m$-CPBA (peroxyacid) | — (makes 3-ring O) | ***Syn* (retains cis/trans)** | Makes reactive epoxide ring |
| **Ozonolysis** | 1. $\ce{O3}$ · 2. $\ce{DMS}$ (or $\ce{Zn/H2O}$) | Cleaves $\ce{C=C}$ completely! | — | Slices $\ce{C=C}$ cleanly into two $\ce{C=O}$ aldehydes/ketones |

#### Alkynes: Double the $\pi$ Bonds, Half-Step Reductions

Alkynes ($\ce{C#C}$) do almost all the same additions—just twice if you use excess reagent! Two super-useful alkyne tricks show up constantly in synthesis:

1. **Dialing your alkene geometry:**
    - $\ce{H2}$ + **Pd/C** reduces an alkyne all the way to an **alkane**.
    - $\ce{H2}$ + **Lindlar's catalyst** (a deliberately "poisoned" Pd catalyst) stops halfway, delivering both H's from the metal surface to give a ***cis* ($Z$) alkene**!
    - **$\ce{Na}$ in liquid $\ce{NH3}$** (dissolving metal reduction) transfers single electrons to give a ***trans* ($E$) alkene**!
2. **Alkynide $\text{S}_\text{N}2$ chain-building:** Deprotonate a terminal alkyne ($\ce{R-C#C-H}$) with strong base $\ce{NaNH2}$ to get an acetylide anion ($\ce{R-C#C-}$), then attack a $1^\circ$ alkyl halide via $\text{S}_\text{N}2$ to forge a **brand-new carbon–carbon bond**!

> **Try It Yourself (4 mins):** Starting from **1-methylcyclohexene**, predict the exact major product (including stereochemistry where relevant) for:
>
> 1. 1. $\ce{BH3\cdot THF}$ · 2. $\ce{H2O2, NaOH}$
> 2. $\ce{Br2}$ in $\ce{CH2Cl2}$
> 3. 1. $\ce{O3}$ · 2. $\ce{DMS}$ *(hint: slicing a double bond inside a ring opens the ring into a single chain with two carbonyl ends!)*

---

### 18. Radical Reactions: Single-Electron Chemistry

Every reaction so far moved electrons **in pairs** (heterolytic bond breaking: one atom takes both electrons). Sometimes, though, a weak bond snaps right down the middle—each atom walks away with **one single unpaired electron** (homolytic cleavage), creating a highly reactive species called a **free radical** ($\ce{R\cdot}$).

To track single electrons, organic chemists swap the standard double-headed arrow for a **single-barbed "fishhook" arrow** ($\rightharpoonup$).

#### The Three Acts of Every Radical Chain Reaction

Think of a radical chain reaction like a row of dominoes where one spark knocks down thousands of molecules:

1. **Initiation (0 radicals → 2 radicals):** Heat ($\Delta$) or UV light ($h\nu$) snaps a weak single bond—like $\ce{Cl-Cl}$, $\ce{Br-Br}$, or an oxygen–oxygen peroxide bond ($\ce{RO-OR}$):
   $$\ce{Br-Br ->[h\nu] 2 Br\cdot}$$
2. **Propagation (1 radical → 1 new radical — the repeating engine!):** The radical steals an atom from a neutral molecule, creating a new radical that keeps the cycle spinning. For radical bromination of an alkane ($\ce{R-H}$):
    - Step 2a: $\ce{Br\cdot + R-H -> H-Br + R\cdot}$
    - Step 2b: $\ce{R\cdot + Br-Br -> R-Br + Br\cdot}$ *(regenerates $\ce{Br\cdot}$ to repeat Step 2a!)*
3. **Termination (2 radicals → 0 radicals):** Whenever two radicals bump into each other ($\ce{Br\cdot + Br\cdot -> Br2}$ or $\ce{R\cdot + R\cdot -> R-R}$), they pair up and stop that chain.

#### Why Bromination Is Picky and Chlorination Is Chaotic

Carbon radicals follow the **exact same stability order as carbocations** (both are electron-deficient $sp^2$ centers!):

$$\text{Methyl} < 1^\circ < 2^\circ < 3^\circ < \text{Allylic / Benzylic}$$

Yet try radical **chlorination** ($\ce{Cl2}, h\nu$) on 2-methylpropane vs. radical **bromination** ($\ce{Br2}, h\nu$):

- **$\ce{Cl\cdot}$ is hyper-reactive and indiscriminate:** Step 2a is strongly exothermic for *any* $\ce{C-H}$ bond, so $\ce{Cl\cdot}$ grabs $1^\circ$, $2^\circ$, and $3^\circ$ hydrogens nearly at random (a messy statistical mixture!).
- **$\ce{Br\cdot}$ is calm and razor-selective:** Step 2a is endothermic, so by the **Hammond Postulate** (an endothermic transition state resembles the radical product!), $\ce{Br\cdot}$ strongly prefers forming the lowest-energy **$3^\circ$ radical**—reacting roughly **1,600× faster** at a $3^\circ$ $\ce{C-H}$ bond than at a $1^\circ$ $\ce{C-H}$ bond! For chemists, radical bromination is the one clean way to turn a boring, unreactive alkane into a reactive $3^\circ$ alkyl bromide!

#### Two Everyday Radical Phenomena You Already Know

- **Anti-Markovnikov $\ce{HBr}$ Addition (with Peroxides, $\ce{ROOR}$):** Normally $\ce{HBr}$ adds Markovnikov via a carbocation. Add a pinch of peroxide ($\ce{ROOR}$) and the mechanism switches to a **radical chain**: $\ce{Br\cdot}$ adds first to the *less hindered* alkene carbon so the unpaired electron lands on the *more substituted* carbon! Result: **anti-Markovnikov** alkyl bromide!
- **Why Oils Go Rancid — and How Antioxidants Stop It:** Polyunsaturated cooking oils contain allylic and doubly-allylic $\ce{C-H}$ bonds right next to $\ce{C=C}$ double bonds. Atmospheric oxygen ($\ce{O2}$, actually a diradical!) slowly initiates radical auto-oxidation chains that chop fatty acids into smelly aldehydes and acids. **Antioxidants** like **Vitamin E ($\alpha$-tocopherol)** and **BHT** sacrifice a phenolic $\ce{O-H}$ hydrogen to quench roaming radicals, forming a super-stable, resonance-delocalized, sterically shielded phenol radical that refuses to keep the destructive chain going!

> **Try It Yourself (3 mins):** You shine UV light on a mixture of **methylcyclopentane** and **$\ce{Br2}$**. Which exact carbon gets brominated as the overwhelming major product, and why would **$\ce{Cl2}$** be a terrible choice for this job?

---

## Part 4: Carbonyls, Aromatics & Seeing Invisible Molecules

### 19. Alcohols, Ethers & Epoxides: Oxidation States & Ring Opening

Alcohols ($\ce{R-OH}$) are the Swiss Army knives of organic synthesis because you can turn them into almost anything else: alkyl halides, alkenes, ethers, aldehydes, ketones, carboxylic acids, or esters.

#### Climbing the Carbon Oxidation Ladder

In general chemistry *(The "Pro Enough" Guide to Chemistry)*, oxidation means losing electrons (higher oxidation state). In organic chemistry, there is an even faster visual shortcut:

- **Oxidation** = adding more $\ce{C-O}$ bonds (or removing $\ce{C-H}$ bonds).
- **Reduction** = adding more $\ce{C-H}$ bonds (or removing $\ce{C-O}$ bonds).

$$\underbrace{\ce{R-CH3}}_{\text{Alkane } (0\text{ C–O})} \xrightarrow{\text{[O]}} \underbrace{\ce{R-CH2OH}}_{1^\circ\text{ Alcohol } (1)} \xrightarrow{\text{[O]}} \underbrace{\ce{R-CHO}}_{\text{Aldehyde } (2)} \xrightarrow{\text{[O]}} \underbrace{\ce{R-COOH}}_{\text{Carboxylic Acid } (3)} \xrightarrow{\text{[O]}} \underbrace{\ce{CO2}}_{\text{Max } (4)}$$

Notice how **alcohol class controls where oxidation stops**:

- **$1^\circ$ alcohol ($\ce{R-CH2OH}$):** Has *two* $\ce{C-H}$ bonds on the alcohol carbon!
    - **Gentle, water-free oxidants** — **PCC** (pyridinium chlorochromate in $\ce{CH2Cl2}$), **DMP** (Dess-Martin periodinane), or the **Swern oxidation** ($\ce{(COCl)2, DMSO, Et3N}$) — stop cleanly at the **aldehyde** ($\ce{R-CHO}$).
    - **Strong aqueous oxidants** — **Jones reagent** ($\ce{CrO3, H2SO4, H2O}$) or hot $\ce{KMnO4}$ — oxidize right past the aldehyde all the way to the **carboxylic acid** ($\ce{R-COOH}$).
- **$2^\circ$ alcohol ($\ce{R2CH-OH}$):** Only one $\ce{C-H}$ bond → *both* gentle (PCC/DMP) and strong (Jones) oxidants give the **ketone** ($\ce{R2C=O}$) and stop.
- **$3^\circ$ alcohol ($\ce{R3C-OH}$):** Zero $\ce{C-H}$ bonds on the alcohol carbon → **no reaction** under normal oxidation!

#### Upgrading $\ce{-OH}$ from a Terrible Leaving Group to a Great One

Remember Section 13? Hydroxide ($\ce{HO-}$) is a terrible leaving group, so $\ce{R-OH + NaBr}$ just sits there staring at you. Chemists use three clean tricks to turn $\ce{-OH}$ into a great leaving group:

1. **Protonation with acid ($\ce{HBr}$, $\ce{HCl}$):** Turns $\ce{-OH}$ into $\ce{-OH2+}$, so neutral $\ce{H2O}$ leaves cleanly.
2. **Conversion to a Tosylate ($\ce{TsCl}$, pyridine):** Turns $\ce{R-OH}$ into $\ce{R-OTs}$ (*with complete retention of stereochemistry!*). Tosylate ($\ce{TsO-}$) is a phenomenal leaving group ready for $\text{S}_\text{N}2$ inversion or $\text{E}2$ elimination.
3. **$\ce{PBr3}$ or $\ce{SOCl2}$ (with pyridine):** Converts $1^\circ$ or $2^\circ$ alcohols straight into $\ce{R-Br}$ or $\ce{R-Cl}$ via clean $\text{S}_\text{N}2$ inversion—with **zero carbocation rearrangements**.

#### Ethers & Epoxides: Calm Solvents vs. Spring-Loaded Triangles

Ordinary open-chain **ethers** ($\ce{R-O-R'}$) are famously unreactive—which is *why* diethyl ether and THF make such great solvents! The standard way to build an ether is the **Williamson Ether Synthesis**: deprotonate an alcohol with $\ce{NaH}$ to get an alkoxide ($\ce{R-O-}$), then attack a **methyl or $1^\circ$ alkyl halide** via $\text{S}_\text{N}2$ *(never try Williamson with a $3^\circ$ halide—you'll get $\text{E}2$ alkene instead!)*.

Now squeeze an ether into a **three-membered ring** ($\ce{C-O-C}$ triangle) and you get an **epoxide** (oxirane). That $60^\circ$ triangle packs roughly **$114\ \text{kJ/mol}$ of ring strain**, turning a sleepy ether into a spring-loaded electrophile that snaps open cleanly when attacked! Even better, you get **complete control over which carbon gets attacked** on an unsymmetrical epoxide:

- **Basic / strong nucleophile conditions** ($\ce{NaOMe}$, $\ce{RMgBr}$, $\ce{LiAlH4}$): Pure $\text{S}_\text{N}2$ logic → nucleophile attacks the **LESS sterically hindered carbon** (backside, *anti* to the oxygen).
- **Acidic conditions** ($\ce{H+}$, $\ce{ROH}$ or $\ce{HBr}$): Acid protonates the epoxide oxygen, pulling massive $\delta+$ onto the more substituted carbon (carbocation-like character!) → weak nucleophile attacks the **MORE substituted carbon** (still *anti* backside!).

> **Try It Yourself (3 mins):** You want to synthesize ***tert*-butyl methyl ether** ($\ce{(CH3)3C-O-CH3}$) via the Williamson ether synthesis. You have two possible pairings:
>
> - Route A: $\ce{(CH3)3C-O- Na+} + \ce{CH3-I}$
> - Route B: $\ce{CH3-O- Na+} + \ce{(CH3)3C-Br}$
>
> Which route works cleanly, and what goes wrong if you try the other route?

---

### 20. Aromaticity & Benzene Chemistry

In 1865, August Kekulé proposed that **benzene ($\ce{C6H6}$)** is a six-membered ring with three alternating double bonds. Yet when chemists dropped $\ce{Br2}$ onto benzene—a test that decolorizes ordinary alkenes in one second flat—**nothing happened!** Hydrogenating benzene also released **$152\ \text{kJ/mol}$ LESS heat** than three ordinary double bonds should have.

Something extraordinary was stabilizing benzene. That "something" is **aromaticity**—an extra layer of quantum-mechanical stability created when $\pi$ electrons circulate continuously around a closed loop of overlapping $p$ orbitals.

#### Hückel's 4-Point Aromaticity Checklist

In 1931, Erich Hückel derived the exact molecular-orbital rule for when a ring earns that huge aromatic stability jackpot. A ring is **aromatic** if—and *only* if—it satisfies **all four** requirements:

1. **Cyclic:** Atoms form a closed ring.
2. **Planar:** The ring lies flat so adjacent $p$ orbitals align parallel.
3. **Fully conjugated:** *Every single atom* in the ring has an available $p$ orbital ($sp^2$ or $sp$—zero $sp^3$ $\ce{CH2}$ "roadblocks"!).
4. **Hückel's Magic Number ($4n + 2$ $\pi$ electrons):** Count all $\pi$ electrons participating in the ring loop (2 per double bond, plus 2 for any lone pair that sits in a ring $p$ orbital, 0 for an empty $p$ orbital). Aromatic rings have **$2, 6, 10, 14, 18\dots$ $\pi$ electrons** ($n = 0, 1, 2, 3\dots$).

What if a ring meets rules 1–3 (cyclic, planar, fully conjugated) but has **$4n$ $\pi$ electrons** ($4, 8, 12\dots$), like cyclobutadiene? It is **anti-aromatic**—*extraordinarily unstable*! (Cyclooctatetraene, with $8$ $\pi$ electrons, literally bends into a non-planar "tub" shape to break rule #2 and escape anti-aromaticity, becoming merely **non-aromatic**.)

> [!NOTE]
> **Heterocycles can be aromatic too!** In **pyridine** (a 6-ring with one $\ce{N}$), nitrogen already contributes 1 electron to a $\ce{C=N}$ double bond (6 $\pi$ electrons total), so its lone pair sits *outside* the ring in an $sp^2$ orbital—making pyridine a great base! In **pyrrole** (a 5-ring with $\ce{-NH-}$ and two double bonds = 4 $\pi$ electrons), nitrogen *must* donate its lone pair into the ring $p$ orbital to reach 6 $\pi$ electrons—so pyrrole is aromatic and *non-basic*. You'll meet these exact rings inside DNA bases in Section 32!

#### Electrophilic Aromatic Substitution (EAS)

Because breaking benzene's aromatic ring permanently costs $152\ \text{kJ/mol}$, benzene refuses to do ordinary alkene additions. Instead, when you hand it a **super-charged electrophile ($\ce{E+}$)**, it runs **Electrophilic Aromatic Substitution (EAS)** in two steps:

1. **Step 1 (Slow):** Benzene's $\pi$ cloud attacks $\ce{E+}$, briefly breaking aromaticity to form a resonance-stabilized carbocation (the **sigma complex** / arenium ion).
2. **Step 2 (Fast):** A weak base plucks off the $\ce{H+}$ on that same carbon, **snapping the $152\ \text{kJ/mol}$ aromatic ring right back into place!** Net result: $\ce{H}$ is swapped for $\ce{E}$.

#### The Big Five EAS Reactions

| Reaction | Reagents | Active Electrophile | Group Installed |
| :--- | :--- | :---: | :--- |
| **Bromination / Chlorination** | $\ce{Br2 / FeBr3}$ or $\ce{Cl2 / FeCl3}$ | Activated $\ce{Br+}$ / $\ce{Cl+}$ | $\ce{-Br}$ / $\ce{-Cl}$ |
| **Nitration** | $\ce{HNO3 / H2SO4}$ | $\ce{NO2+}$ (nitronium) | $\ce{-NO2}$ |
| **Sulfonation** | $\ce{SO3 / H2SO4}$ (fuming) | $\ce{SO3H+}$ | $\ce{-SO3H}$ (reversible!) |
| **Friedel–Crafts Alkylation** | $\ce{R-Cl / AlCl3}$ | $\ce{R+}$ (carbocation) | $\ce{-R}$ *(watch rearrangements!)* |
| **Friedel–Crafts Acylation** | $\ce{RCOCl / AlCl3}$ | $\ce{R-C#O+}$ (acylium) | $\ce{-COR}$ *(NO rearrangements!)* |

#### Directing Effects: Where Does the Second Group Go?

When benzene *already* carries one substituent, that group controls both **how fast** the second reaction runs and **which position** (*ortho* = 1,2; *meta* = 1,3; *para* = 1,4) the new electrophile enters:

- **Electron-Donating Groups (EDGs) — Activators & *Ortho/Para* Directors:** Groups with lone pairs on the attached atom ($\ce{-OH, -OR, -NH2, -NHCOR}$) donate electron density into the ring by resonance; alkyl groups ($\ce{-CH3, -R}$) donate by hyperconjugation. They make the ring faster and stabilize the *ortho* and *para* sigma complexes!
- **Electron-Withdrawing Groups (EWGs) — Deactivators & *Meta* Directors:** Groups with a $\delta+$ or full `+` atom directly attached to the ring ($\ce{-NO2, -CN, -SO3H, -COOH, -COR, -CF3}$) suck electrons *out* of the ring, slowing EAS down and destabilizing *ortho*/*para* attack—leaving *meta* as the least-bad option! *(Friedel–Crafts reactions fail completely on strongly deactivated rings like nitrobenzene!)*
- **The Halogen Exception ($\ce{-F, -Cl, -Br, -I}$):** Halogens pull electrons inductively (**deactivating**—slower than benzene), *yet* they still have lone pairs that donate by resonance to stabilize the *ortho*/*para* sigma complex (**ortho/para directors**)!

> **Try It Yourself (4 mins):**
> 1. Test the **cyclopentadienyl anion** ($\ce{C5H5-}$, a 5-membered ring with two double bonds and one lone pair on a $\ce{CH-}$ carbon) against Hückel's 4 rules. Is it aromatic? *(Fun fact: that's why cyclopentadiene has an astonishingly low $\text{p}K_a \approx 16$ for a hydrocarbon!)*
> 2. If you nitrate **toluene** (methylbenzene) with $\ce{HNO3/H2SO4}$, which positions (*ortho/para* vs. *meta*) get the nitro group? What if you nitrate **acetophenone** ($\ce{Ph-C(=O)CH3}$) instead?

---

### 21. Aldehydes & Ketones: Nucleophilic Addition

Welcome to the beating heart of second-semester organic chemistry: the **carbonyl group ($\ce{C=O}$)**. Because oxygen is much more electronegative than carbon, the $\ce{C=O}$ bond is strongly polarized ($\ce{\overset{\delta+}{C}=\overset{\delta-}{O}}$)—and its resonance contributor ($\ce{C+-O-}$) screams **"electrophile right here!"**

In **aldehydes** ($\ce{R-CHO}$) and **ketones** ($\ce{R-CO-R'}$), the carbonyl carbon is bonded only to carbons and hydrogens—both **terrible leaving groups** ($\ce{H-}$ and $\ce{R-}$ will *never* get kicked out!). So when a nucleophile attacks an aldehyde or ketone, the $\pi$ bond flips up onto oxygen and **stays there**—giving **Nucleophilic Addition** (turning a flat $sp^2$ carbonyl into a tetrahedral $sp^3$ alcohol or derivative).

#### Why Aldehydes Always Beat Ketones in Reactivity

Compare an aldehyde ($\ce{R-CHO}$) with a ketone ($\ce{R-CO-R'}$). Aldehydes react faster for **two reinforcing reasons**:

1. **Sterics:** A tiny hydrogen atom leaves the aldehyde carbonyl wide open; two bulky carbon chains crowd a ketone.
2. **Electronics:** Alkyl groups donate a little electron density inductively, partially neutralizing the ketone's $\delta+$ charge; an aldehyde only has one alkyl group, so its carbonyl carbon stays hungrier ($\delta+$).

#### Five Must-Know Reactions of Aldehydes & Ketones

1. **Hydride Reductions (Making Alcohols):**
    - **$\ce{NaBH4}$ (sodium borohydride):** Mild, selective hydride ($\ce{H-}$) donor. Reduces **aldehydes → $1^\circ$ alcohols** and **ketones → $2^\circ$ alcohols** right in methanol or water—leaving esters and carboxylic acids completely untouched!
    - **$\ce{LiAlH4}$ (lithium aluminum hydride, LAH):** The nuclear option of hydride donors! Reduces aldehydes, ketones, esters, carboxylic acids, and even amides. Must be run in dry ether/THF because it reacts violently with water.
2. **Grignard Reagents ($\ce{R-MgBr}$ — Building C–C Bonds!):**
    - Treat an alkyl or aryl halide with magnesium metal in dry ether and you invert carbon's polarity: $\ce{R-\overset{\delta-}{C}-MgBr}$ behaves like a raging **carbanion nucleophile ($\ce{R-}$)**!
    - Attack formaldehyde → $1^\circ$ alcohol; attack any other aldehyde → $2^\circ$ alcohol; attack a ketone → $3^\circ$ alcohol (after acidic aqueous workup $\ce{H3O+}$).
    - **Golden Grignard Rule:** Grignard reagents are ALSO ferocious bases ($\text{p}K_a$ of conjugate alkane $\approx 50$)! Any stray water, alcohol ($\ce{-OH}$), amine ($\ce{-NH}$), or carboxylic acid instantly destroys your Grignard reagent via acid-base proton transfer (`R-MgBr + H2O → R-H + Mg(OH)Br`).
3. **Acetals (and Protecting Groups):**
    - React an aldehyde or ketone with **2 equivalents of an alcohol** (or 1 equivalent of a diol like ethylene glycol, $\ce{HOCH2CH2OH}$) plus catalytic acid ($\ce{H+}$) and you form a cyclic **acetal** ($\ce{R2C(OR')2}$)—with a **hemiacetal** ($\ce{R2C(OH)(OR')}$, key to glucose rings!) halfway through.
    - **Why chemists love cyclic acetals:** Acetals are totally **immune to bases, Grignards, and $\ce{LiAlH4}$**—yet pop right back into the original aldehyde/ketone with aqueous acid ($\ce{H3O+}$)! Think of an acetal as painter's tape that shields a ketone while you run a Grignard reaction elsewhere on the molecule.
4. **Imines & Enamines (Nitrogen Nucleophiles):**
    - Aldehyde/ketone + **$1^\circ$ amine ($\ce{R'NH2}$)** + trace acid (pH ~4–5) → **imine** ($\ce{R2C=NR'}$ + $\ce{H2O}$). (Vitally important in vision—rhodopsin binds retinal via an imine!)
    - Aldehyde/ketone + **$2^\circ$ amine ($\ce{R'2NH}$)** + trace acid → **enamine** ($\ce{C=C-NR'2}$).
5. **The Wittig Reaction (Turning $\ce{C=O}$ into $\ce{C=C}$):**
    - React an aldehyde or ketone with a **phosphorus ylide** ($\ce{Ph3P+-C-R2}$, written $\ce{Ph3P=CR2}$), and oxygen trades places with the ylide's carbon cleanly—building an **exact alkene** with zero ambiguity about double-bond location (driven by the rock-solid $\ce{P=O}$ bond in triphenylphosphine oxide byproduct).

> **Try It Yourself (4 mins):** You want to synthesize **1-phenylethanol** ($\ce{Ph-CH(OH)-CH3}$) using a Grignard reaction. Show **two different combinations** of (aldehyde + Grignard reagent) that both build this exact carbon–carbon bond!

---

### 22. Carboxylic Acids & Derivatives: The Reactivity Ladder & Soap

What changes when the carbonyl carbon is attached to a heteroatom ($\ce{-Cl, -OOCR, -OR', -OH, -NH2}$) instead of just carbon or hydrogen? Now the carbonyl carbon **has a potential leaving group**!

Instead of stopping at tetrahedral addition, the tetrahedral intermediate **collapses back down**, reforming the rock-solid $\ce{C=O}$ double bond and **kicking out the leaving group**! That two-step **Addition → Elimination** dance is called **Nucleophilic Acyl Substitution**—and it explains the entire chemistry of carboxylic acids, esters, amides, soap, aspirin, and proteins.

![Carbonyl derivative reactivity ladder from acyl chloride down to amide alongside the two-step nucleophilic acyl substitution mechanism](figures/fig08_carbonyl_ladder.svg)
*Figure 8. The Carbonyl Reactivity Ladder. Reactions run smoothly "downhill" (replacing a better leaving group with a stronger base/worse leaving group). Going "uphill" requires activating the carbonyl first—for example, converting a carboxylic acid into an acyl chloride with $\ce{SOCl2}$.*

#### Why the Ladder Orders Exactly This Way

Two forces work hand-in-hand down Figure 8:

1. **Leaving-group quality:** $\ce{Cl-}$ ($\text{p}K_a$ of $\ce{HCl} = -7$) leaps off effortlessly; carboxylate ($\ce{RCOO-}$, $\text{p}K_a\ 4.8$) leaves happily; alkoxide ($\ce{RO-}$, $\text{p}K_a\ 16$) needs a push; amide anion ($\ce{NH2-}$, $\text{p}K_a\ 38$) practically refuses to leave!
2. **Resonance stabilization of the starting carbonyl:** Nitrogen is less electronegative than oxygen, so in an **amide**, nitrogen's lone pair pours generously into the $\ce{C=O}$ bond, calming down the carbonyl carbon's $\delta+$ hunger. That is why amides sit at the ultra-stable bottom of the ladder—thank goodness, because your muscles, skin, and enzymes are held together by amide (peptide) bonds!

**How to use the ladder in 3 seconds:**

- **Downhill = Easy!** Drop an alcohol into an acyl chloride or acid anhydride → instant **ester**! Drop an amine into an acyl chloride, anhydride, or ester → **amide**! *(This is literally how aspirin is made conceptually in Part 5: salicylic acid's phenol $\ce{-OH}$ attacks acetic anhydride—running cleanly downhill!)*
- **Uphill = Activate first!** Want to turn a sluggish carboxylic acid ($\ce{R-COOH}$) into an ester or amide? Either convert it to the top-of-the-ladder **acyl chloride** with thionyl chloride ($\ce{SOCl2}$), or use an acid catalyst (**Fischer esterification**: $\ce{RCOOH + R'OH <=>[\text{cat. } \ce{H2SO4}] RCOOR' + H2O}$, driven forward by Le Châtelier's principle using excess alcohol or removing water!).

#### Saponification: How Chemists Turn Cooking Oil Into Soap

Boil an ester with aqueous base ($\ce{NaOH, H2O}$) and you trigger **saponification** (literally *"soap-making"*, from Latin *sapo*):

1. $\ce{HO-}$ attacks the ester carbonyl → tetrahedral intermediate → kicks out $\ce{RO-}$ to yield a carboxylic acid ($\ce{R-COOH}$).
2. **The irreversible lock:** The strongly basic alkoxide ($\ce{RO-}$) immediately rips the acidic proton off $\ce{R-COOH}$ to form the resonance-stabilized **carboxylate salt** ($\ce{R-COO- Na+}$) + alcohol ($\ce{ROH}$). Because that final acid-base step has $K_{\text{eq}} \approx 10^{11}$, saponification runs 100% to completion!

Natural animal fats and vegetable oils are **triglycerides**—triesters of glycerol linked to three long-chain fatty acids (12–18 carbons long). Saponify olive oil or coconut oil with $\ce{NaOH}$ and you get glycerol plus **sodium carboxylate salts = soap!** Each soap molecule has a long greasy nonpolar hydrocarbon tail (dissolves oil/dirt) capped by an ionic water-loving carboxylate head (dissolves in water). In wash water, soap molecules self-assemble into spherical **micelles**—greasy tails tucked inward trapping oil droplets, charged heads facing outward so water rinses the grime clean away!

> **Try It Yourself (3 mins):** Using Figure 8, predict whether each reaction happens cleanly **directly (downhill)** or **fails / needs activation (uphill)**:
>
> 1. Acetyl chloride ($\ce{CH3COCl}$) + excess methylamine ($\ce{CH3NH2}$) → $N$-methylacetamide
> 2. Acetamide ($\ce{CH3CONH2}$) + $\ce{NaCl}$ → acetyl chloride
> 3. Acetic anhydride ($\ce{(CH3CO)2O}$) + ethanol ($\ce{CH3CH2OH}$) → ethyl acetate

---

### 23. Enols, Enolates & Building Carbon-Carbon Skeletons

So far, carbonyl carbons have played the role of **electrophiles**. Now shift your eyes **one carbon over**—to the **$\alpha$-carbon** (the carbon sitting right next door to $\ce{C=O}$). Suddenly, the molecule grows a **nucleophilic** superpower!

#### Why $\alpha$-Hydrogens Are Surprisingly Acidic

An ordinary alkane $\ce{C-H}$ proton has $\text{p}K_a \approx 50$—basically glued on forever. Yet a ketone's $\alpha$-$\ce{C-H}$ has **$\text{p}K_a \approx 20$** (a $10^{30}$-fold jump in acidity!), and a proton sandwiched *between two carbonyls* ($\beta$-diketone or malonate) drops all the way to **$\text{p}K_a \approx 9\text{--}13$**!

Why? Apply **ARIO** (Section 7): pluck off an $\alpha$-proton and the resulting negative charge on the $\alpha$-carbon **delocalizes by resonance straight onto the electronegative carbonyl oxygen**, forming an **enolate anion**:

$$\ce{R-C(=O)-CH2- <-> R-C(O-)=CH2}$$

Even in neutral water or weak acid/base, carbonyls sit in rapid equilibrium with a tiny percentage of their neutral **enol** tautomer ($\ce{R-C(OH)=CH2}$)—a constitutional isomer swap called **keto-enol tautomerism** *(not resonance, because an actual H atom moves!)*.

#### Kinetic vs. Thermodynamic Enolates (Picking Which Side Reacts)

Suppose you have an unsymmetrical ketone like **2-methylcyclohexanone**, with two *different* $\alpha$-carbons—one less crowded ($\ce{-CH2-}$) and one more substituted ($\ce{-CH(CH3)-}$). You can choose *which* enolate forms just by choosing your base and temperature:

- **Kinetic Enolate (Fastest to form, LESS substituted $\ce{C=C}$):** Use a gigantic, super-strong, bulky base—**LDA** (lithium diisopropylamide, $\text{p}K_a$ of conjugate acid $\approx 36$)—in cold THF at **$-78^\circ\text{C}$**. LDA irreversibly grabs the easiest, least crowded proton on the open side!
- **Thermodynamic Enolate (Most stable, MORE substituted $\ce{C=C}$):** Use a smaller, weaker, reversible base—**$\ce{NaOEt}$ in ethanol at room temperature**. Protons hop on and off reversibly until equilibrium settles on the more substituted, more stable double bond!

#### Building Carbon Chains: Aldol & Claisen Reactions

Once you generate a nucleophilic **enolate** ($\ce{C-}$), what's the best electrophile to attack? **Another carbonyl!**

1. **The Aldol Reaction (Aldehyde/Ketone + Enolate):**
    - Base generates an enolate from one molecule of aldehyde/ketone; its $\alpha$-carbon attacks the $\ce{C=O}$ carbon of a second molecule → forms a **$\beta$-hydroxy carbonyl** (an **"aldol"** = *ald*ehyde + alcoh*ol*).
    - **Add mild heat ($\Delta$):** The $\beta$-hydroxy group eliminates water cleanly to form a conjugated **$\alpha,\beta$-unsaturated carbonyl** (an **enone**)—driven by the extra stability of conjugating $\ce{C=C}$ right next to $\ce{C=O}$!
2. **The Claisen Condensation (Ester + Ester Enolate):**
    - Exact same idea, except with **esters** ($\ce{R-CH2-COOR'}$)! Because esters have an $\ce{-OR'}$ leaving group, the tetrahedral intermediate collapses to kick out $\ce{R'O-}$, building a **$\beta$-ketoester** (driven forward by final deprotonation of the super-acidic proton between the two carbonyls!).
    - *Match your alkoxide base ($\ce{NaOEt}$) to your ester's alcohol group ($\ce{-OEt}$)* so you don't accidentally scramble the ester (transesterification)!

> [!TIP]
> **Biochemistry sneak peek:** Your cells synthesize every fatty acid and cholesterol molecule inside you using enzyme-catalyzed **Claisen condensations** (linking two-carbon acetyl-CoA thioester units) and break down glucose in glycolysis using a **retro-aldol** reaction (splitting a 6-carbon sugar cleanly into two 3-carbon pieces)! Organic chemistry literally *is* the operating system of life.

> **Try It Yourself (4 mins):** Treat **acetaldehyde** ($\ce{CH3-CHO}$) with aqueous $\ce{NaOH}$:
>
> 1. Write the structure of the **aldol addition product** (3-hydroxybutanal) formed at low temperature.
> 2. Write the structure of the **aldol condensation product** (but-2-enal) formed when you warm the mixture gently.

---

### 24. Spectroscopy: How Chemists See Invisible Molecules

Molecules are roughly a thousand times smaller than the wavelength of visible light—you can *never* zoom in with an optical microscope and read off where an $\ce{-OH}$ group sits. So how do chemists prove with 99.99% certainty what is sitting in a white powder vial?

They combine **four complementary spectroscopic clues**—each answering one specific structural question:

1. **Degree of Unsaturation (IHD):** How many rings and $\pi$ bonds exist?
2. **Mass Spectrometry (MS):** How heavy is the molecule, and how does it shatter?
3. **Infrared Spectroscopy (IR):** Which functional groups are present?
4. **Nuclear Magnetic Resonance ($^1\text{H}$ and $^{13}\text{C}$ NMR):** Exactly how are all the carbons and hydrogens wired together?

#### Clue 1: Index of Hydrogen Deficiency (IHD / Degree of Unsaturation)

Before touching any instrument, if you know a molecular formula $\ce{C}_c\ce{H}_h\ce{N}_n\ce{O}_o\ce{X}_x$ (where $\ce{X = F, Cl, Br, I}$), calculate its **IHD**:

$$\text{IHD} = \frac{2c + 2 + n - h - x}{2}$$

*(Notice oxygen doesn't even change the formula—skip $\ce{O}$ and $\ce{S}$!)* Every unit of IHD equals **one ring OR one $\pi$ bond**:

- $\text{IHD} = 0$: Completely saturated open chain (no rings, no double/triple bonds).
- $\text{IHD} = 1$: One double bond ($\ce{C=C}$ or $\ce{C=O}$) OR one ring.
- $\text{IHD} = 2$: One triple bond, two double bonds, two rings, or one ring + one double bond.
- **$\text{IHD} \ge 4$: Immediate red alert for a BENZENE RING!** (1 ring + 3 $\pi$ bonds = 4 IHD!).

#### Clue 2: Mass Spectrometry (MS) — Weighing & Shattering

A mass spectrometer ionizes molecules into positively charged radical cations ($\ce{M+^{\bullet}}$), sends them through a magnetic or electric analyzer sorted by **mass-to-charge ratio ($m/z$)**, and records both the intact **molecular ion peak ($M^+$)** (giving the exact molecular weight!) and characteristic broken **fragment peaks** (the tallest peak is the **base peak**, set to 100%).

Three fast MS giveaways every Pro Enough chemist spots instantly:

- **The Nitrogen Rule:** A neutral organic molecule with an **odd** molecular weight contains an **odd number of nitrogen atoms** (1, 3, ...); an **even** molecular weight means **zero or an even number** of nitrogens.
- **Bromine signature ($M$ and $M+2$ in a 1:1 ratio):** Natural bromine is ~50.7% $^{79}\text{Br}$ and ~49.3% $^{81}\text{Br}$—so a molecule with one Br shows twin molecular ion peaks of **equal height** 2 mass units apart!
- **Chlorine signature ($M$ and $M+2$ in a 3:1 ratio):** Natural chlorine is ~75.8% $^{35}\text{Cl}$ and ~24.2% $^{37}\text{Cl}$—a **3:1** $M : M+2$ doublet!

#### Clue 3: Infrared Spectroscopy (IR) — Functional Group Fingerprints

Covalent bonds behave like tiny molecular springs vibrating constantly. Shine infrared light through a sample and each bond absorbs only the exact frequency (reported in **wavenumbers, $\tilde{\nu}$ in $\text{cm}^{-1}$**) that matches its stretching vibration! Stronger bonds and lighter atoms vibrate at *higher* wavenumbers.

Ignore the messy right half of an IR spectrum below $1500\ \text{cm}^{-1}$ (the complex **fingerprint region**). Focus like a laser on **just four diagnostic zones** above $1500\ \text{cm}^{-1}$:

![Simulated clean IR spectra stacking 1-butanol (alcohol), 2-butanone (ketone), and hexane (alkane) highlighting key functional group absorption bands](figures/fig09_ir_spectra.svg)
*Figure 9. Reading IR spectra at a glance. A broad, smooth dip around 3300 $\text{cm}^{-1}$ screams alcohol O–H; a razor-sharp intense dagger near 1715 $\text{cm}^{-1}$ screams carbonyl C=O; clean baselines in both zones point to a plain hydrocarbon.*

| Wavenumber ($\text{cm}^{-1}$) | Bond & Shape | What It Tells You |
| :--- | :--- | :--- |
| **3200–3550** (broad, smooth U) | $\ce{O-H}$ (alcohol) | Classic hydrogen-bonded alcohol dip (Figure 9, top) |
| **2500–3300** (very broad, messy) | $\ce{O-H}$ (carboxylic acid) | Huge hairy beard overlapping the C–H region (+ C=O peak!) |
| **3300–3500** (medium, 1 or 2 spikes) | $\ce{N-H}$ (amine/amide) | $1^\circ$ $\ce{NH2}$ gives 2 spikes; $2^\circ$ $\ce{NH}$ gives 1 spike |
| **2850–3100** | $\ce{C-H}$ stretches | Just **below 3000** = $sp^3$ C–H; just **above 3000** = $sp^2$ (alkene/aromatic); sharp **3300** = terminal alkyne $\equiv\ce{C-H}$ |
| **2100–2260** (sharp) | $\ce{C#C}$ or $\ce{C#N}$ | Triple bond zone (nothing else lives here!) |
| **1680–1760** (strong, sharp dagger) | **$\ce{C=O}$ (carbonyl)** | Ester ~1740, Aldehyde ~1725, Ketone ~1715, Acid ~1710, Amide ~1660 |

#### Clue 4: $^1\text{H}$ and $^{13}\text{C}$ NMR Spectroscopy — The Ultimate Blueprint

**Nuclear Magnetic Resonance (NMR)** places your sample inside a powerful superconducting magnet and pings atomic nuclei ($^1\text{H}$ protons or $^{13}\text{C}$ carbons) with radio waves—the exact same physics behind hospital **MRI** scans! Surrounding electrons partially **shield** each nucleus from the magnet. Nearby electronegative atoms ($\ce{O, N, X}$) or $\pi$ systems pull electron density away (**deshielding**), shifting the signal to the left (**downfield**, higher $\delta$ in parts per million, ppm, measured relative to tetramethylsilane **TMS** at $0.00\ \text{ppm}$).

Every single $^1\text{H}$ NMR spectrum hands you **four crystal-clear pieces of information**:

1. **Number of signals = number of unique proton environments** (symmetry reduces the count!).
2. **Chemical Shift ($\delta$, ppm) = electronic neighborhood:**
    - $0.9\text{--}1.8\ \text{ppm}$: Plain alkane $\ce{C-H}$ ($\ce{-CH3, -CH2-, -CH<}$)
    - $2.0\text{--}2.6\ \text{ppm}$: Next to a $\ce{C=O}$ (carbonyl $\alpha$-H), aromatic ring (benzylic), or $\ce{C=C}$ (allylic)
    - $3.3\text{--}4.5\ \text{ppm}$: Directly attached to an electronegative atom ($\ce{H-C-O}$, $\ce{H-C-Cl/Br}$)
    - $4.5\text{--}6.5\ \text{ppm}$: Alkene ($\ce{C=C-H}$)
    - $6.5\text{--}8.5\ \text{ppm}$: **Aromatic ring ($\ce{Ar-H}$)** — unmistakable!
    - $9.5\text{--}10.0\ \text{ppm}$: **Aldehyde ($\ce{-CHO}$)**
    - $10.5\text{--}12.5\ \text{ppm}$: **Carboxylic acid ($\ce{-COOH}$)**
3. **Integration (peak area) = relative number of protons** in each signal (e.g., `2H : 3H : 3H`).
4. **Splitting / Multiplicity (The $n + 1$ Rule) = number of NONEQUIVALENT neighboring protons** on directly adjacent carbons!
    - If a proton has **$n$ equivalent neighbors** on adjacent carbon(s), its peak splits into **$n + 1$ lines** (with heights following Pascal's triangle):
        - $n = 0$ → **Singlet (s)** (1 peak)
        - $n = 1$ → **Doublet (d)** (1:1)
        - $n = 2$ → **Triplet (t)** (1:2:1)
        - $n = 3$ → **Quartet (q)** (1:3:3:1)
        - $n = 6$ → **Septet** (classic isopropyl $\ce{-CH(CH3)2}$ signature paired with a 6H doublet!)

Look how effortlessly **ethyl acetate** ($\ce{CH3COOCH2CH3}$) reads straight off its $^1\text{H}$ NMR spectrum:

![Simulated 400 MHz 1H NMR spectrum of ethyl acetate showing chemical shift, integration, and quartet/singlet/triplet n+1 splitting](figures/fig10_nmr_ethyl_acetate.svg)
*Figure 10. Simulated 400 MHz $^1\text{H}$ NMR spectrum of ethyl acetate. A quartet (2H) paired with a triplet (3H) is the unmistakable fingerprint of an ethyl group ($\ce{-CH2CH3}$); the shift to $\delta\ 4.12\ \text{ppm}$ proves the $\ce{-CH2-}$ is bonded directly to oxygen rather than the carbonyl carbon!*

#### Bonus Power-Up: $^{13}\text{C}$ NMR in 15 Seconds

Proton-decoupled $^{13}\text{C}$ NMR shows **one sharp single line per unique carbon** (no splitting clutter!) across $0\text{--}220\ \text{ppm}$:

- $0\text{--}50\ \text{ppm}$: Alkane $sp^3$ carbons
- $50\text{--}90\ \text{ppm}$: $\ce{C-O}$ / $\ce{C-N}$ / $\ce{C-X}$ (and alkynes)
- $100\text{--}155\ \text{ppm}$: Alkene and **aromatic** $sp^2$ carbons
- $160\text{--}185\ \text{ppm}$: **Carboxylic acids, esters, amides** ($\ce{C=O}$)
- $190\text{--}220\ \text{ppm}$: **Aldehydes and ketones** ($\ce{C=O}$)

Count the $^{13}\text{C}$ lines for ethyl acetate ($\ce{CH3-C(=O)-O-CH2-CH3}$): **4 unique signals** (one ester $\ce{C=O}$ around $171\ \text{ppm}$, one $\ce{O-CH2}$ around $60\ \text{ppm}$, and two $\ce{CH3}$ signals around $21$ and $14\ \text{ppm}$). Instant confirmation!

> **Try It Yourself (4 mins):** Predict the **number of $^1\text{H}$ NMR signals**, their **approximate chemical shift zones**, **integrations**, and **splitting patterns** ($n+1$ rule) for **methyl propanoate** ($\ce{CH3-CH2-C(=O)-O-CH3}$)—an isomer of ethyl acetate! How could you tell methyl propanoate apart from ethyl acetate in 5 seconds flat?

---

## Part 5: Running Hands-On Project — From Willow Bark to Aspirin & Beyond

Time to put every tool from Parts 1–4 to work on one cohesive, real-world mission: **reading, designing, analyzing, and verifying real organic molecules**—starting with the three pain relievers sitting in nearly every medicine cabinet, then designing routes on paper, cracking three spectroscopy mysteries, running safe kitchen-bench polarity and chromatography tests, and checking 3D shapes interactively.

---

### 25. Project Kickoff: Dissecting Three Medicine-Cabinet Classics

Before designing a molecule, a Pro Enough chemist reads existing molecules like a mechanic popping the hood of a car. Let's inspect **aspirin** (acetylsalicylic acid), **acetaminophen** (paracetamol / Tylenol), and **ibuprofen** (Advil / Motrin) side by side:

| Property | Aspirin ($\ce{C9H8O4}$) | Acetaminophen ($\ce{C8H9NO2}$) | Ibuprofen ($\ce{C13H18O2}$) |
| :--- | :--- | :--- | :--- |
| **IHD (Rings + $\pi$)** | **6** (benzene 4 + 2 $\ce{C=O}$) | **5** (benzene 4 + 1 $\ce{C=O}$) | **5** (benzene 4 + 1 $\ce{C=O}$) |
| **Functional Groups** | Benzene ring, **carboxylic acid**, **ester** | Benzene ring, **phenol ($\ce{-OH}$)**, **amide** | Benzene ring, **carboxylic acid**, alkyl chains |
| **Chiral Centers?** | 0 (achiral) | 0 (achiral) | **1** ($(S)$-ibuprofen is active!) |
| **Most Acidic Proton ($\text{p}K_a$)** | $\ce{-COOH}$ ($\text{p}K_a \approx 3.5$) | Phenolic $\ce{-OH}$ ($\text{p}K_a \approx 9.4$) | $\ce{-COOH}$ ($\text{p}K_a \approx 4.9$) |
| **Dissolves in aq. $\ce{NaHCO3}$?** | **Yes** (deprotonates to water-soluble salt) | **No** (phenol is too weak for $\ce{HCO3-}$!) | **Yes** (deprotonates to water-soluble salt) |

Look how much real-world behavior pops straight out of Parts 1 and 2:

- **Why aqueous $\ce{NaHCO3}$ separates aspirin from acetaminophen:** Bicarbonate's conjugate acid ($\ce{H2CO3}$) has $\text{p}K_a \approx 6.4$. It happily deprotonates aspirin's carboxylic acid ($3.5 < 6.4$) into an ionic, water-soluble sodium salt, while leaving acetaminophen's weaker phenolic $\ce{-OH}$ ($9.4 > 6.4$) completely neutral and stuck in an organic layer! That single ARIO trick is how organic chemists separate drug mixtures in a separatory funnel.
- **Why stomach pH vs. blood pH matters:** In acidic stomach fluid ($\text{pH} \approx 2$), both aspirin and ibuprofen are mostly **neutral**—nonpolar enough to slip straight across fatty cell membranes into your bloodstream. Once they hit blood ($\text{pH} \approx 7.4$), they ionize almost 100% into charged carboxylates, keeping them dissolved and circulating!

Let's verify the molecular weights, IHD, and Henderson–Hasselbalch ionization percentages (`f_ionized = 1 / (1 + 10**(pKa - pH))`) with a tiny Python check:

```python
AW = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999}
drugs = [
    ("Aspirin",       {"C": 9,  "H": 8,  "O": 4}, 3.5),
    ("Acetaminophen", {"C": 8,  "H": 9,  "N": 1, "O": 2}, 9.4),
    ("Ibuprofen",     {"C": 13, "H": 18, "O": 2}, 4.9),
]
for name, f, pka in drugs:
    ihd = (2*f.get("C",0) + 2 + f.get("N",0) - f.get("H",0)) // 2
    mw = sum(AW[el] * cnt for el, cnt in f.items())
    f_stom = 1 / (1 + 10**(pka - 2.0))
    f_blood = 1 / (1 + 10**(pka - 7.4))
    print(f"{name:14s} MW={mw:6.2f}  IHD={ihd}  pKa={pka:3.1f}  "
          f"stomach={f_stom*100:4.1f}%  blood={f_blood*100:5.1f}%")
```
```text
Aspirin        MW=180.16  IHD=6  pKa=3.5  stomach= 3.1%  blood=100.0%
Acetaminophen  MW=151.16  IHD=5  pKa=9.4  stomach= 0.0%  blood=  1.0%
Ibuprofen      MW=206.28  IHD=5  pKa=4.9  stomach= 0.1%  blood= 99.7%
```

> **Try It Yourself (3 mins):** **Naproxen** ($\ce{C14H14O3}$, $\text{p}K_a \approx 4.2$) contains two fused benzene rings (a naphthalene ring), a methoxy ether ($\ce{-OCH3}$), and a carboxylic acid ($\ce{-COOH}$) attached to a chiral carbon. Calculate naproxen's **IHD** by hand, and predict whether it will dissolve in aqueous $\ce{NaHCO3}$ ($\text{p}K_a$ of $\ce{H2CO3} \approx 6.4$).

---

### 26. Thinking Backward: Retrosynthesis on Paper

How do synthetic chemists plan a multi-step route to a target molecule without flailing in the dark? They work **backward from the target** using **retrosynthetic analysis** (pioneered by Nobel laureate E. J. Corey), drawing fat open **retrosynthetic arrows ($\Longrightarrow$)** meaning *"can be made from."*

```mermaid
flowchart LR
    T["Target Molecule"] --> D["Identify Key Bond Disconnection"]
    D --> S["Check Reactivity Ladder & Selectivity"]
    S --> F["Write Forward Sequence & Reagents"]
    F --> V["Verify with Expected IR / NMR"]
```

Let's walk through **two classic conceptual retrosyntheses** strictly on paper:

#### Blueprint A: Willow Bark (Salicylic Acid) to Aspirin

- **Target:** **Aspirin** (2-acetoxybenzoic acid) has a benzene ring bearing a carboxylic acid ($\ce{-COOH}$) and an *ortho* **ester** ($\ce{-O-C(=O)CH3}$).
- **Disconnection ($\Longrightarrow$):** Mentally slice the ester's $\ce{O-C(=O)}$ bond! That breaks aspirin into **salicylic acid** (a phenol $\ce{-OH}$ nucleophile + untouched $\ce{-COOH}$) and an **acetyl electrophile** ($\ce{CH3-C(=O)-LG}$).
- **Why acetic anhydride beats acetic acid:** Check the Carbonyl Reactivity Ladder (Figure 8)! Phenols are weaker nucleophiles than ordinary alcohols because their oxygen lone pair is busy resonating into the benzene ring. Reacting salicylic acid with plain acetic acid is sluggish and reversible. Instead, chemists pair salicylic acid with **acetic anhydride** ($\ce{(CH3CO)2O}$, rung #2 on the ladder) + a trace acid catalyst ($\ce{H3PO4}$). The reaction runs cleanly **downhill**, kicking out acetic acid as a great leaving group and leaving aspirin's carboxylic acid untouched!
- **Spectroscopic verification check:** How would you confirm on paper that salicylic acid actually converted into aspirin? In IR, the broad phenolic $\ce{O-H}$ shrinks while a brand-new **ester $\ce{C=O}$ peak** appears around **$1755\ \text{cm}^{-1}$** alongside the acid $\ce{C=O}$ at $1690\ \text{cm}^{-1}$; in $^1\text{H}$ NMR, a sharp new **3H singlet** pops up near **$\delta\ 2.35\ \text{ppm}$** for the new acetyl $\ce{-CH3}$!

#### Blueprint B: Building Banana Oil (Isopentyl Acetate) & $N$-Ethylbenzamide

1. **Isopentyl acetate** ($\ce{CH3COO-CH2CH2CH(CH3)2}$, the exact ester behind banana aroma and honeybee alarm pheromones):
    - *Slice the ester C–O bond* $\Longrightarrow$ **acetic acid** + **3-methylbutan-1-ol** (isopentyl alcohol).
    - *Forward route:* Classic **Fischer esterification** (excess acetic acid + isopentyl alcohol + catalytic $\ce{H2SO4}$, heating to drive off water) OR downhill reaction with **acetyl chloride** + pyridine.
2. **$N$-Ethylbenzamide** ($\ce{Ph-C(=O)-NHCH2CH3}$, a simple aromatic amide):
    - *Slice the amide C–N bond* $\Longrightarrow$ **benzoic acid** ($\ce{PhCOOH}$) + **ethylamine** ($\ce{CH3CH2NH2}$).
    - *Watch the classic trap!* If you simply mix benzoic acid and ethylamine at room temperature, you do **NOT** get an amide—you get an instant **acid-base salt** ($\ce{PhCOO- + H3N+CH2CH3}$)! To beat the trap, climb to the top of the ladder first: Step 1 treats $\ce{PhCOOH}$ with **$\ce{SOCl2}$** to make **benzoyl chloride** ($\ce{PhCOCl}$); Step 2 adds **2 equivalents of $\ce{CH3CH2NH2}$** (one acts as nucleophile, the second neutralizes the $\ce{HCl}$ byproduct) → clean amide!

> **Try It Yourself (4 mins):** Plan a clean 2-step synthesis on paper starting from **benzene** to make **1-phenylethanol** ($\ce{Ph-CH(OH)-CH3}$). *(Hint: Step 1 installs a two-carbon ketone onto benzene via EAS; Step 2 reduces that ketone to a secondary alcohol!)*

---

### 27. Spectroscopy Detective Cases #1 & #2: Cracking Unknowns

Real organic chemists treat spectra like forensic crime scenes. Never guess blindly—always run the **4-step detective protocol**: **(1) IHD from formula → (2) Functional groups from IR → (3) Fragments/isotopes from MS → (4) Connectivity from $^1\text{H}$ NMR.**

#### Case #1: Mystery Liquid A — Formula $\ce{C4H8O2}$

- **Data given:**
    - **MS:** Molecular ion $M^+ = 88$ (even → 0 nitrogens); strong fragment at $m/z = 43$ ($\ce{CH3C#O+}$).
    - **IR:** **No broad peak** at 3200–3550 $\text{cm}^{-1}$; **very strong sharp peak at $1740\ \text{cm}^{-1}$**; strong C–O peak near $1240\ \text{cm}^{-1}$.
    - **$^1\text{H}$ NMR:** $\delta\ 4.12$ (quartet, 2H), $\delta\ 2.05$ (singlet, 3H), $\delta\ 1.26$ (triplet, 3H).
- **Step-by-step deduction:**
    1. **IHD:** $(2(4) + 2 - 8)/2 = \mathbf{1}$ → one ring or one double bond.
    2. **IR:** Strong peak at $1740\ \text{cm}^{-1}$ with zero O–H rules out carboxylic acids and alcohols and screams **ester ($\ce{-COO-}$)**! That accounts for both oxygens AND our single unit of IHD!
    3. **NMR pieces:**
        - A **quartet (2H)** + **triplet (3H)** is the classic **ethyl group ($\ce{-CH2-CH3}$)**!
        - Because the $\ce{-CH2-}$ quartet sits all the way downfield at **$\delta\ 4.12\ \text{ppm}$**, it MUST be bonded directly to the ester **oxygen** ($\ce{-O-CH2CH3}$), NOT the carbonyl carbon (which would sit around $\delta\ 2.3$).
        - The remaining **3H singlet at $\delta\ 2.05\ \text{ppm}$** is an isolated methyl group attached directly to the carbonyl ($\ce{CH3-C(=O)-}$).
    4. **Verdict:** Snap the two halves together → **$\ce{CH3-C(=O)-O-CH2CH3}$ (ethyl acetate)**—confirming Figure 10! Check formula: $\ce{C4H8O2}$, MW = 88. Case closed!

#### Case #2: Mystery Fragrance B — Formula $\ce{C8H8O}$

- **Data given:**
    - **MS:** $M^+ = 120$, base peak at $m/z = 105$ ($M - 15$, loss of a $\ce{CH3}$ radical!), strong peak at $m/z = 77$ ($\ce{C6H5+}$, classic phenyl cation!).
    - **IR:** Weak C–H bands just above $3000\ \text{cm}^{-1}$ ($sp^2$ C–H); sharp intense **$\ce{C=O}$ peak at $1685\ \text{cm}^{-1}$** (slightly lower than $1715\ \text{cm}^{-1}$ because conjugation with a ring weakens the $\ce{C=O}$ spring slightly!); NO aldehyde C–H peaks at 2720/2820 $\text{cm}^{-1}$.
    - **$^1\text{H}$ NMR:** $\delta\ 7.96$ (multiplet, 2H), $\delta\ 7.50$ (multiplet, 3H), $\delta\ 2.60$ (singlet, 3H).
- **Step-by-step deduction:**
    1. **IHD:** $(2(8) + 2 - 8)/2 = \mathbf{5}$! Whenever $\text{IHD} \ge 4$, suspect a **benzene ring** (4 IHD) + **one extra $\pi$ bond** (1 IHD).
    2. **NMR + MS confirm benzene:** Five aromatic protons ($\delta\ 7.5\text{--}8.0$, total **5H**) + MS peak at $m/z = 77$ proves a **monosubstituted benzene ring ($\ce{C6H5-}$)**!
    3. **Leftover atoms:** $\ce{C8H8O} - \ce{C6H5} = \ce{C2H3O}$ (with 1 remaining IHD). IR says conjugated carbonyl ($\ce{C=O}$), and the remaining NMR signal is a **3H singlet at $\delta\ 2.60\ \text{ppm}$** (a methyl next to $\ce{C=O}$!).
    4. **Verdict:** **$\ce{C6H5-C(=O)-CH3}$ (acetophenone)**—a sweet, orange-blossom-scented fragrance ingredient!

> **Try It Yourself (4 mins):** Crack **Mini-Mystery C** ($\ce{C3H6O}$):
>
> - **IR:** Strong sharp peak at $1715\ \text{cm}^{-1}$; no broad O–H.
> - **$^1\text{H}$ NMR:** Just **ONE single sharp peak** at $\delta\ 2.10\ \text{ppm}$ (singlet, 6H).
>
> Compute IHD and name the exact everyday molecule!

---

### 28. Spectroscopy Detective Case #3: The Isopropyl Ester Challenge (Plus Python Checker)

Let's level up to a trickier puzzle where two isomers look tempting—and verify every number computationally.

#### Case #3: Mystery Ester D — Formula $\ce{C5H10O2}$

- **Data given:**
    - **IR:** Strong sharp $\ce{C=O}$ at $1740\ \text{cm}^{-1}$; no O–H band.
    - **$^1\text{H}$ NMR:**
    - $\delta\ 3.68$ (singlet, 3H)
    - $\delta\ 2.55$ (septet—7 lines!—1H)
    - $\delta\ 1.18$ (doublet, 6H)
    - **$^{13}\text{C}$ NMR:** 4 signals total ($\delta\ 177,\ 51,\ 34,\ 19\ \text{ppm}$).
- **Step-by-step deduction:**
    1. **IHD:** $(2(5) + 2 - 10)/2 = \mathbf{1}$ (ester $\ce{C=O}$).
    2. **Spot the famous isopropyl motif:** Whenever you see a **1H septet** ($6+1=7$ lines!) paired with a **6H doublet** ($1+1=2$ lines!), stop everything—you are looking at an **isopropyl group, $\ce{-CH(CH3)2}$**! Notice also that the two methyl groups are chemically identical by symmetry, which is why **5 carbons produce only 4 $^{13}\text{C}$ NMR signals**!
    3. **Which side of the ester holds the isopropyl vs. the methyl?** Look closely at the chemical shifts:
        - **Candidate 1 (Methyl isobutyrate, $\ce{(CH3)2CH-C(=O)-O-CH3}$):** Here, the **3H methyl** is attached directly to oxygen ($\ce{-O-CH3}$ → $\delta \approx 3.7$, singlet!), while the **1H methine** sits next to the carbonyl ($\ce{-CH-C=O}$ → $\delta \approx 2.5$, septet!).
        - **Candidate 2 (Isopropyl acetate, $\ce{CH3-C(=O)-O-CH(CH3)2}$):** Here, the **1H methine** would be directly on oxygen ($\ce{-O-CH}$ → $\delta \approx 5.0$!), and the **3H singlet** would sit down near $\delta \approx 2.0$!
    4. **Verdict:** $\delta\ 3.68$ (3H singlet) + $\delta\ 2.55$ (1H septet) is an airtight match for **methyl isobutyrate** (a fruity apricot/apple flavor ester)!

#### Quick Python Spectroscopy Formula & Mass Checker

Whenever you solve a spectroscopy problem, a 12-line Python helper checks your IHD, exact monoisotopic $M^+$, and Nitrogen Rule in one second:

```python
MONO = {"C": 12.000, "H": 1.0078, "N": 14.003, "O": 15.995, "Cl": 34.969, "Br": 78.918}

def check_formula(counts):
    c, h, n = counts.get("C", 0), counts.get("H", 0), counts.get("N", 0)
    x = counts.get("Cl", 0) + counts.get("Br", 0) + counts.get("F", 0) + counts.get("I", 0)
    ihd = (2*c + 2 + n - h - x) / 2
    mass = sum(MONO[k] * v for k, v in counts.items())
    return ihd, round(mass, 3), ("odd N" if round(mass) % 2 else "0 or even N")

for label, f in [("Case 1 (C4H8O2)", {"C":4,"H":8,"O":2}),
                 ("Case 2 (C8H8O)",  {"C":8,"H":8,"O":1}),
                 ("Case 3 (C5H10O2)",{"C":5,"H":10,"O":2})]:
    print(f"{label:18s} -> IHD={check_formula(f)[0]:.0f}, M+={check_formula(f)[1]}, {check_formula(f)[2]}")
```

> **Try It Yourself (3 mins):** Suppose an unknown ester with formula $\ce{C5H10O2}$ instead shows $^1\text{H}$ NMR signals at **$\delta\ 5.00$ (septet, 1H)**, **$\delta\ 2.04$ (singlet, 3H)**, and **$\delta\ 1.24$ (doublet, 6H)**. Name the exact ester and explain which peak proved the orientation!

---

### 29. Kitchen Lab: Polarity, Emulsions & Paper Chromatography ($R_f$ Values)

Reading about polarity, hydrogen bonding, and micelles is great—*seeing* them separate real dye molecules on your kitchen counter makes the intuition permanent. Both experiments below are 100% safe household chemistry (wash hands afterward and keep food separate).

#### Experiment A: Paper Chromatography & Measuring $R_f$ Values

Every organic chemistry lab uses **Thin-Layer Chromatography (TLC)** to track reactions and test purity. Coffee-filter **paper chromatography** runs on the exact same physics:

- **Stationary phase (the paper):** Cellulose fibers covered in polar $\ce{-OH}$ groups!
- **Mobile phase (the solvent):** Water (very polar) or 70% isopropyl rubbing alcohol (moderately polar, use with open window ventilation and no open flames).
- **The race:** As capillary action pulls solvent up the strip, dye molecules constantly partition between clinging to the paper and riding in the solvent. We quantify how far each dye travels using the **Retention Factor ($R_f$)**:

$$R_f = \frac{\text{distance traveled by dye spot (from pencil start line)}}{\text{distance traveled by solvent front (from start line)}}$$

$R_f$ is always between $0$ and $1$.

**Hands-on steps (15 minutes):**

1. Cut a white coffee filter into a $3\ \text{cm} \times 12\ \text{cm}$ strip. Draw a light horizontal **pencil** line (never pen ink—pencil graphite is pure carbon and won't dissolve!) $2\ \text{cm}$ from the bottom.
2. Put a tiny dark dot of **black washable felt-tip marker** (plus brown or green markers side-by-side) right on the pencil line and let it dry 10 seconds.
3. Pour $1\ \text{cm}$ of tap water into a clear drinking glass. Hang the strip over a pencil resting across the rim so the bottom tip dips into the water—keeping the **ink dots strictly ABOVE the waterline!**
4. Watch for 10 minutes as the "black" ink magically separates into vibrant bands of cyan, magenta, and yellow dyes! Pull the strip out before the water reaches the top, mark the wet **solvent front** in pencil, measure each color band's center with a ruler, and compute each dye's $R_f$. *(Bonus: repeat with rubbing alcohol and a crushed spinach leaf dot to watch green chlorophyll separate from yellow-orange beta-carotene—the nonpolar orange carotene sprints near the solvent front with a high $R_f$!)*

#### Experiment B: Breaking & Building an Emulsion (Surfactants in Action)

1. Add $2\ \text{tbsp}$ water and $2\ \text{tbsp}$ vegetable oil (triglycerides—long nonpolar hydrocarbon chains) to a clear jar with a tight lid. Shake hard for 10 seconds and set it down: within a minute, hydrogen-bonded water squeezes the nonpolar oil right back into a floating top layer.
2. Now add **5 drops of liquid dish soap** (synthetic amphiphilic surfactants like sodium lauryl sulfate, with an ionic sulfate head and a 12-carbon tail—or a dab of mustard/egg-yolk lecithin!) and shake again.
3. The two phases lock into a creamy **emulsion**! Millions of surfactant molecules wrap each microscopic oil droplet with nonpolar tails inward and charged heads outward into the water—the exact micelle chemistry you learned in Section 22!

> **Try It Yourself (5 mins):** In a paper chromatography run, your solvent front moved $8.0\ \text{cm}$ above the pencil line. A blue dye band stopped at $6.4\ \text{cm}$ and a red dye band stopped at $2.8\ \text{cm}$. Compute the **$R_f$ value** of each dye. Using water as the polar mobile phase, which dye interacts more strongly with the water versus the cellulose paper?

---

### 30. Seeing Molecules in 3D: MolView & Ball-and-Stick Verification

Human brains were not wired to rotate tetrahedral wedges and cyclohexane ring flips purely on flat 2D paper. Professional medicinal chemists use 3D modeling software *every single day*—and you can inspect any molecule in this guide in interactive 3D for free right in your web browser.

#### Free 3D Viewing with MolView & PubChem

1. Open **MolView** (`molview.org`) or **PubChem** (`pubchem.ncbi.nlm.nih.gov`, click **3D Conformer** on any compound page).
2. Search for **`aspirin`** and spin it slowly with your mouse:
    - Notice the benzene ring is **100% razor-flat** ($sp^2$ aromatic planarity, Section 20!).
    - Look closely at the ester group ($\ce{-O-C(=O)CH3}$) right next to the carboxylic acid ($\ce{-COOH}$): because those two *ortho* groups crowd each other sterically, the ester plane actually **twists almost perpendicular** to the benzene ring! You would never guess that from a flat textbook drawing.
3. Now search for **`(S)-ibuprofen`** vs. **`(R)-ibuprofen`**, or **`(R)-carvone`** vs. **`(S)-carvone`**. Rotate the stereocenter so the tiny white hydrogen atom (#4) points straight *away* from your nose, then trace priorities 1 → 2 → 3 right on screen!
4. Search for **`methylcyclohexane`**: see the non-flat **chair conformation** with your own eyes, and verify that the methyl group naturally minimizes into the spacious **equatorial** position!

#### Physical Models: Toothpicks, Gumdrops, or a \$20 Kit

If you are taking an organic chemistry course, an inexpensive plastic ball-and-stick molecular model kit (typically \$15–\$25 online)—or even gumdrops and toothpicks from the grocery store!—pays for itself in ten minutes flat:

- Build **cyclohexane** and physically push C1 down and pull C4 up with your thumbs: feeling the ring snap from one chair to the flipped chair makes axial ↔ equatorial swaps unforgettable.
- Build **both mirror images of 2-butanol** (four different colors on one central carbon) and try twisting them to overlap. The moment you physically fail to superimpose them, chirality clicks for life!

> **Try It Yourself (5 mins):** Open `molview.org` (or `pubchem.ncbi.nlm.nih.gov`), load **caffeine** ($\ce{C8H10N4O2}$) in 3D, and rotate it edge-on. Is the fused double-ring core of caffeine flat or puckered? Why—what does that tell you about the hybridization and resonance of those ring nitrogens?

---

## Part 6: Real-World Organic Chemistry & Troubleshooting

### 31. Polymers & Everyday Materials: Chains of Carbon

Almost every plastic, synthetic fiber, rubber tire, and superglue in modern life is a **polymer**—a giant macromolecule built by stitching thousands of tiny organic **monomers** into long carbon-based chains. Despite hundreds of trade names, almost all synthetic polymers are built by just **two mechanisms** you already recognize from Parts 3 and 4!

#### 1. Addition (Chain-Growth) Polymerization — Opening Alkenes

Take an alkene monomer ($\ce{CH2=CH-R}$) and spark a **radical**, **cationic**, or **anionic** chain reaction (Section 18). Each $\pi$ bond snaps open to form a brand-new $\sigma$ bond to the next monomer—zero atoms are lost (100% atom economy!). Change that one single side group $\ce{-R}$ and you change the entire material:

| Monomer | Side Group ($\ce{R}$) | Polymer Name | Everyday Uses |
| :--- | :--- | :--- | :--- |
| Ethylene ($\ce{CH2=CH2}$) | $\ce{-H}$ | **Polyethylene (HDPE / LDPE)** | Milk jugs, grocery bags, pipes |
| Propylene | $\ce{-CH3}$ | **Polypropylene (PP)** | Food tubs, living hinges, car bumpers |
| Vinyl chloride | $\ce{-Cl}$ | **PVC** | Plumbing pipes, wire insulation |
| Styrene | $\ce{-Ph}$ (benzene) | **Polystyrene (PS)** | Foam cups, rigid CD/model plastics |
| Tetrafluoroethylene ($\ce{CF2=CF2}$) | Four $\ce{-F}$'s | **PTFE (Teflon)** | Nonstick pans, chemical-resistant seals |

#### 2. Condensation (Step-Growth) Polymerization — Carbonyl Acyl Substitution

Take two monomers that each have **two reactive ends**—for example, a diacid (or diacyl chloride) plus a diamine or diol—and run repeated **nucleophilic acyl substitutions** (Section 22), spitting out a small molecule like $\ce{H2O}$ or $\ce{HCl}$ at every link:

- **Polyamides (Nylon & Kevlar):** Diacid + diamine → chains linked by rugged **amide bonds**! In **Kevlar**, rigid benzene rings between the amides align into tightly hydrogen-bonded crystalline sheets stronger pound-for-pound than steel.
- **Polyesters (PET):** Terephthalic acid + ethylene glycol → clear, recyclable soda bottles and fleece fabric, linked by **ester bonds**.

#### Why Structure Dictates Toughness (Branching & Crosslinking)

- **Linear unbranched chains (HDPE)** pack tightly like dry spaghetti → strong, rigid milk jugs.
- **Branched chains (LDPE)** can't pack neatly → soft, flexible plastic wrap.
- **Crosslinked chains (vulcanized rubber, epoxy):** Covalent bridges (such as sulfur $\ce{-S-S-}$ bridges in car tires) weld neighboring chains into one giant 3D network so the material stretches and snaps back instead of melting!

> **Try It Yourself (3 mins):** Look at the recycling triangle on the bottom of two plastic items nearby (`#1 PET`, `#2 HDPE`, `#5 PP`, `#6 PS`). Match each code to the table above and identify whether it was made by **addition** (alkene opening) or **condensation** (ester/amide) polymerization!

---

### 32. Biomolecules: Organic Chemistry Inside You

If you ever take biochemistry, here is the single best confidence boost you can carry in the door: **biochemistry is just organic chemistry running in warm salt water with protein catalysts.** Every major class of biomolecule is built from the exact functional groups and mechanisms you already mastered:

1. **Carbohydrates (Sugars & Starches):** Simple sugars like **D-glucose** ($\ce{C6H12O6}$) have an aldehyde at C1 and five alcohol $\ce{-OH}$ groups. In water, the C5 $\ce{-OH}$ loops around and attacks the C1 aldehyde intramolecularly to form a strain-free **6-membered cyclic hemiacetal** sitting in a **cyclohexane-like chair** (Section 9 & Section 21)! Link glucose rings via **acetal** (glycosidic) bonds and you get digestible **starch** ($\alpha$-axial link) or rigid tree-trunk **cellulose** ($\beta$-equatorial link)—same monomer, one tiny stereochemical flip!
2. **Amino Acids & Proteins:** Twenty natural building blocks, each carrying a basic **amine** ($\ce{-NH2}$), an acidic **carboxylic acid** ($\ce{-COOH}$), and a unique side chain on a chiral carbon (all L-configuration—mostly $(S)$!). At body pH 7.4, they exist as neutral-overall **zwitterions** ($\ce{^{+}H3N-CHR-COO-}$). Link them head-to-tail through resonance-flattened **amide (peptide) bonds** and the chain folds into $\alpha$-helices, $\beta$-sheets, and precision molecular machines (**enzymes**) that speed up cellular reactions by factors of $10^{12}$ or more!
3. **Lipids (Fats, Oils & Cell Membranes):** Long nonpolar hydrocarbon chains capped with polar heads. **Saturated fats** (butter) have straight all-single-bond chains that pack tightly into solids at room temperature. **Unsaturated oils** (olive oil) contain ***cis* ($Z$) double bonds** that put permanent $30^\circ$ kinks in the tail so the chains can't stack—keeping them liquid! Swap one fatty acid on a triglyceride for a charged **phosphate group** and you get **phospholipids**, which self-assemble into the bilayer membranes enclosing every cell in your body.
4. **Nucleic Acids (DNA & RNA):** A repeating backbone of 5-carbon sugars linked by **phosphate esters**, carrying four flat **aromatic heterocyclic bases** (adenine, guanine, cytosine, thymine/uracil). Complementarily shaped hydrogen-bond donors and acceptors lock **A to T** (2 H-bonds) and **G to C** (3 H-bonds) inside the famous double helix—pure organic supramolecular chemistry storing the source code of life.

> **Try It Yourself (3 mins):** Explain in two sentences—using only **stereochemistry** and **intermolecular forces**—why olive oil (rich in *cis*-oleic acid) is a liquid on your kitchen counter while butter (rich in saturated stearic acid) is a solid!

---

### 33. How Modern Organic Chemists Actually Work (and Green Chemistry)

Textbook mechanisms from the 1950s teach the mental models, but walk into a modern pharmaceutical or materials lab in 2026 and you will see a sleek blend of catalysis, computation, and green engineering:

- **Transition-Metal Cross-Coupling:** Building carbon–carbon bonds between two $sp^2$ benzene rings used to be brutal. Palladium-catalyzed **Suzuki–Miyaura cross-coupling** (2010 Nobel Prize) snaps an aryl halide ($\ce{Ar-Br}$) and a mild, air-stable boronic acid ($\ce{Ar'-B(OH)2}$) together like magnetic snaps—now one of the most widely run reactions in drug discovery.
- **Asymmetric Catalysis:** Instead of wasting half your product separating a racemic mixture (Section 12), modern chemists add a tiny pinch (often $< 1\ \text{mol\%}$) of a **chiral catalyst** or engineered enzyme that steers the reaction straight to $> 99\%\,ee$ of the single desired enantiomer!
- **Cheminformatics & SMILES Strings:** Computers can't read skeletal drawings directly, so chemists encode molecules as compact plain-text **SMILES** strings (Simplified Molecular Input Line Entry System). Look how clean aspirin is in SMILES:
  ```text
  CC(=O)Oc1ccccc1C(=O)O
  ```
  Read it straight off: `CC(=O)O` (acetyl ester oxygen) attached to `c1ccccc1` (aromatic 6-ring, lowercase `c` = aromatic!) with `C(=O)O` (carboxylic acid) right next door (*ortho*)! Software tools like Python's **RDKit** and databases like PubChem search millions of molecules in milliseconds using SMILES.
- **The 12 Principles of Green Chemistry:** Pioneered by Paul Anastas and John Warner, modern process chemistry optimizes not just yield, but **atom economy** (what fraction of reactant atoms actually end up in the final product rather than landfill waste), **catalytic over stoichiometric reagents** (ditching toxic chromium oxidants like PCC/Jones in favor of benign catalytic oxidations), and **safer solvents** (water, ethanol, or ethyl acetate instead of chlorinated solvents like $\ce{CH2Cl2}$ or benzene).

> **Try It Yourself (2 mins):** Decode these two short SMILES strings into everyday molecule names you already know from this guide:
>
> 1. `CC(=O)C`
> 2. `CCO`

---

### 34. My Mechanism, Synthesis, or Spectrum Makes No Sense — Now What?

Every organic chemist—from first-semester beginners to tenured professors—draws an impossible intermediate or misreads an NMR peak eventually. **Don't panic and don't erase the whole page.** Walk through this **7-point troubleshooting playbook** in order; 95% of bugs pop right out in under 60 seconds:

1. **Check for a "Texas Carbon" (5 Bonds to Carbon!):**
    - *Symptom:* You pushed a nucleophile or lone pair onto a carbon and forgot to break an existing bond.
    - *Fix:* Count visible bonds **plus implied hydrogens** on every carbon you touched. Neutral carbon = 4 bonds; carbocation = 3 bonds; **5 bonds is physically impossible!** Every time an arrow arrives at a saturated carbon or a carbonyl carbon, another bond (a leaving group or a $\pi$ bond) MUST simultaneously leave.
2. **Check Curved-Arrow Direction (Never Push a `+` Charge!):**
    - *Symptom:* You drew an arrow starting at $\ce{H+}$ or $\ce{C+}$ pointing toward a nucleophile.
    - *Fix:* Arrows **always track electrons**, never atoms or positive charges! Start every arrow tail at a lone pair, negative charge, or bond, and point the head *toward* the electron-poor atom.
3. **Check for Missed Carbocation Rearrangements:**
    - *Symptom:* Your predicted product is a constitutional isomer of the real major product after an $\text{S}_\text{N}1$, $\text{E}1$, or $\ce{HX}$/acid-hydration addition.
    - *Fix:* Whenever a $2^\circ$ carbocation appears, pause and scan every neighbor carbon for a **1,2-hydride shift** or **1,2-methyl shift** that upgrades it to a $3^\circ$, allylic, or benzylic carbocation!
4. **Re-Run the $\text{S}_\text{N}2 / \text{S}_\text{N}1 / \text{E}2 / \text{E}1$ Checklist:**
    - *Symptom:* You tried $\text{S}_\text{N}2$ on a $3^\circ$ halide, or $\text{S}_\text{N}1$ on a $1^\circ$ halide, or forgot that $t\text{-}\ce{BuOK}$ gives the *Hofmann* alkene.
    - *Fix:* Flip back to Section 16's flowchart: strong bulky base = $\text{E}2$ Hofmann; $3^\circ$ + strong base = $\text{E}2$; $3^\circ$ + weak solvent = $\text{S}_\text{N}1/\text{E}1$; $1^\circ$ + strong nucleophile = $\text{S}_\text{N}2$.
5. **Audit Stereochemistry (Inversion, Racemization, *Syn* vs. *Anti*):**
    - *Symptom:* Your connectivity matches, yet the wedges and dashes are wrong.
    - *Fix:* Ask four rapid questions: Did an $\text{S}_\text{N}2$ invert a stereocenter? Did an $\text{S}_\text{N}1$ or planar carbonyl addition create a **racemic** 50:50 mix? Was the alkene addition ***syn*** ($\ce{H2/Pd}$, $\ce{BH3}$, $m$-CPBA) or ***anti*** ($\ce{Br2}$)? Did $\text{E}2$ require an *anti-periplanar* axial $\beta$-H?
6. **Hunt for Acid-Base Clashes & Unprotected Groups:**
    - *Symptom:* Your planned synthesis uses a Grignard reagent ($\ce{RMgBr}$) or $\ce{LiAlH4}$ on a molecule that also contains an $\ce{-OH}$, $\ce{-NH}$, or $\ce{-COOH}$—or mixes an acid directly with an amine expecting an amide.
    - *Fix:* Acid-base proton transfers are millions of times faster than nucleophilic attacks! Protect sensitive alcohols (e.g., as silyl ethers) or ketones (as cyclic acetals), or activate carboxylic acids with $\ce{SOCl2}$ first.
7. **Fix Spectroscopy Traps (IHD First, Integration Ratios, Exchangeable Protons):**
    - *Symptom:* Your proposed structure has the wrong number of signals, wrong hydrogens, or a mystery broad peak that refuses to split.
    - *Fix:* First re-verify **IHD** from the formula (did you forget a ring or benzene's 4 IHD?). Second, remember NMR integration is a *ratio* (`1:2` could mean `2H:4H` or `3H:6H`—scale it to match the formula's total H's!). Third, remember $\ce{-OH}$ and $\ce{-NH}$ protons often appear as **broad singlets** that shift unpredictably and vanish completely when shaken with $\ce{D2O}$!

> [!IMPORTANT]
> **The Single Best Debugging Habit in Organic Chemistry:** Before calling any mechanism finished, run a **Conservation of Charge & Atoms audit** on every intermediate: the sum of formal charges on the left side of every reaction arrow MUST equal the sum of formal charges on the right side. If a charge magically appeared or vanished out of thin air, you missed a proton transfer or miscounted a lone pair!

> **Try It Yourself (4 mins):** Spot the **exact mistake** in each of these three "broken" chemistry proposals:
>
> 1. Proposal A: React $\ce{HO-CH2CH2-Br}$ with $\ce{Mg}$ in dry ether to make the Grignard reagent $\ce{HO-CH2CH2-MgBr}$.
> 2. Proposal B: React $(R)$-2-chlorobutane with $\ce{NaCN}$ in DMSO to obtain $(R)$-2-methylbutanenitrile via $\text{S}_\text{N}2$.
> 3. Proposal C: Push a curved arrow from $\ce{H+}$ toward the oxygen lone pair of water to form $\ce{H3O+}$.

---

## Appendix A: The "Pro Enough" Organic Chemistry Cheat Sheet

Grouped by job so you can scan any pattern in seconds.

### 1. Functional Groups & IUPAC Priority (Highest to Lowest)

| Priority | Functional Group | Structure | Suffix (Principal) | Prefix (Substituent) |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **Carboxylic Acid** | $\ce{R-COOH}$ | `-oic acid` | `carboxy-` |
| 2 | **Ester** | $\ce{R-COOR'}$ | `-oate` | `alkoxycarbonyl-` |
| 3 | **Amide** | $\ce{R-CONH2}$ | `-amide` | `carbamoyl-` |
| 4 | **Aldehyde** | $\ce{R-CHO}$ | `-al` | `oxo-` / `formyl-` |
| 5 | **Ketone** | $\ce{R-CO-R'}$ | `-one` | `oxo-` |
| 6 | **Alcohol** | $\ce{R-OH}$ | `-ol` | `hydroxy-` |
| 7 | **Amine** | $\ce{R-NH2}$ | `-amine` | `amino-` |
| 8 | **Alkene / Alkyne** | $\ce{C=C}$ / $\ce{C#C}$ | `-ene` / `-yne` | `alkenyl-` / `alkynyl-` |
| 9 | **Ether / Halide / Alkane** | $\ce{R-O-R'}$ / $\ce{R-X}$ | `-ane` | `alkoxy-` / `halo-` |

### 2. The ARIO Rule & 10-Anchor $\text{p}K_a$ Ladder

Compare conjugate-base stability in priority order: **(1) Atom** (electronegativity across a row; size down a column) → **(2) Resonance** → **(3) Induction** → **(4) Orbital** ($sp > sp^2 > sp^3$). Equilibrium always favors the **higher $\text{p}K_a$** (weaker acid).

| Acid | $\text{p}K_a$ | Acid | $\text{p}K_a$ |
| :--- | :---: | :--- | :---: |
| $\ce{HI / HBr / HCl}$ | $-10$ to $-7$ | $\ce{H2O / ROH}$ (alcohols) | 15.7–17 |
| $\ce{H3O+ / ROH2+}$ | $-2$ | Ketone / Aldehyde $\alpha$-$\ce{H}$ | $\approx 20$ |
| $\ce{RCOOH}$ (carboxylic acids) | 4–5 | Terminal alkyne ($\ce{RC#CH}$) | $\approx 25$ |
| $\ce{RNH3+}$ / Phenol ($\ce{PhOH}$) | 9–11 | Amine ($\ce{RNH2}$) / Alkane ($\ce{RH}$) | 38 / 50 |
| $\beta$-Dicarbonyl $\alpha$-$\ce{H}$ | 9–13 | — | — |

### 3. $\text{S}_\text{N}2 / \text{S}_\text{N}1 / \text{E}2 / \text{E}1$ Decision Matrix

| Substrate | Strong Nu / Weak Base ($\ce{I-, CN-, RS-, N3-}$) | Strong Small Base ($\ce{HO-, RO-}$) | Strong Bulky Base ($t\text{-}\ce{BuO-}$, LDA) | Weak Nu / Weak Base ($\ce{H2O, ROH}$) |
| :--- | :--- | :--- | :--- | :--- |
| **Methyl / $1^\circ$** | **$\text{S}_\text{N}2$** (inversion) | **$\text{S}_\text{N}2$** major | **$\text{E}2$** (Hofmann) | No reaction |
| **$2^\circ$** | **$\text{S}_\text{N}2$** (polar aprotic) | **$\text{E}2$** major (Zaitsev) | **$\text{E}2$** (Hofmann) | Slow $\text{S}_\text{N}1/\text{E}1$ (rearranges!) |
| **$3^\circ$** | No $\text{S}_\text{N}2$ | **$\text{E}2$** (Zaitsev) | **$\text{E}2$** (Hofmann) | **$\text{S}_\text{N}1 + \text{E}1$** (heat → $\text{E}1$) |

### 4. Key Reagent Toolbox

| Goal | Go-To Reagent(s) | Outcome / Key Rule |
| :--- | :--- | :--- |
| $1^\circ$ alcohol → aldehyde | **PCC** or **DMP** or **Swern** | Stops cleanly at aldehyde (water-free) |
| $1^\circ$ alcohol → carboxylic acid | **Jones ($\ce{CrO3/H2SO4}$)** or $\ce{KMnO4}$ | Full oxidation |
| Alcohol → alkyl bromide/chloride | **$\ce{PBr3}$** or **$\ce{SOCl2}$ / pyridine** | Clean $\text{S}_\text{N}2$ inversion, zero rearrangement |
| Alcohol → tosylate leaving group | **$\ce{TsCl}$ / pyridine** | Retention of stereochemistry; turns $\ce{-OH}$ into great LG |
| Alkene → Markovnikov alcohol (no shift) | 1. $\ce{Hg(OAc)2, H2O}$ · 2. $\ce{NaBH4}$ | No carbocation rearrangement |
| Alkene → Anti-Markovnikov alcohol | 1. $\ce{BH3\cdot THF}$ · 2. $\ce{H2O2, NaOH}$ | *Syn* addition; $\ce{-OH}$ on less substituted C |
| Alkene → Epoxide / Oxidative cleavage | **$m$-CPBA** / **1. $\ce{O3}$, 2. DMS** | *Syn* epoxide / slices $\ce{C=C}$ into two $\ce{C=O}$ |
| Alkyne → *cis* or *trans* alkene | **$\ce{H2}$ / Lindlar** (*cis*) · **$\ce{Na/NH3}$** (*trans*) | Controlled partial reductions |
| Aldehyde/Ketone → Alcohol | **$\ce{NaBH4}$** (mild) or **$\ce{LiAlH4}$** (strong) | $\ce{LiAlH4}$ also reduces esters, acids, amides |
| Forge new $\ce{C-C}$ bond on $\ce{C=O}$ | **Grignard ($\ce{RMgBr}$)** then $\ce{H3O+}$ | Strictly dry; kills any $\ce{-OH/-NH/-COOH}$ |
| Kinetic vs. Thermodynamic enolate | **LDA, $-78^\circ\text{C}$** vs. **$\ce{NaOEt}$, RT** | Less substituted vs. more substituted enolate |
| Activate carboxylic acid uphill | **$\ce{SOCl2}$** | Makes acyl chloride (top of reactivity ladder!) |

### 5. Spectroscopy Quick-Scan Reference (IR, $^1\text{H}$ NMR, $^{13}\text{C}$ NMR)

**Formula IHD:** $\text{IHD} = \frac{2C + 2 + N - H - X}{2}$ (benzene ring = 4).

| IR Wavenumber ($\text{cm}^{-1}$) | Bond | $^1\text{H}$ NMR $\delta$ (ppm) | Proton Type | $^{13}\text{C}$ NMR $\delta$ (ppm) | Carbon Type |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 3200–3550 (broad U) | Alcohol $\ce{O-H}$ | 0.9–1.8 | Alkane $\ce{C-H}$ | 0–50 | Alkane $sp^3$ |
| 2500–3300 (very broad) | Acid $\ce{O-H}$ | 2.0–2.6 | $\alpha$ to $\ce{C=O}$ / $\ce{Ar}$ / $\ce{C=C}$ | 50–90 | $\ce{C-O, C-N, C-X}$ |
| 3300–3500 (1–2 spikes) | Amine/Amide $\ce{N-H}$ | 3.3–4.5 | $\ce{H-C-O}$ / $\ce{H-C-X}$ | 100–155 | Alkene / Aromatic |
| 2850–3100 | $sp^3$ (<3000) / $sp^2$ (>3000) $\ce{C-H}$ | 4.5–6.5 | Alkene $\ce{C=C-H}$ | 160–185 | Ester / Acid / Amide $\ce{C=O}$ |
| 2100–2260 (sharp) | $\ce{C#C}$ / $\ce{C#N}$ | 6.5–8.5 | Aromatic $\ce{Ar-H}$ | 190–220 | Aldehyde / Ketone $\ce{C=O}$ |
| 1660–1760 (strong, sharp) | **Carbonyl $\ce{C=O}$** | 9.5–10.0 / 10.5–12.5 | Aldehyde / Acid $\ce{H}$ | — | — |

---

## Appendix B: The "Pro Enough" Glossary of Organic Chemistry

Every technical term, reagent abbreviation, and piece of organic jargon used in this guide—translated into plain English.

### A
- **Acetal:** A carbon bonded to two alkoxy ($\ce{-OR}$) groups ($\ce{R2C(OR')2}$), formed from an aldehyde or ketone plus excess alcohol and catalytic acid; widely used as a base-stable protecting group.
- **Achiral:** A molecule that is superimposable on its own mirror image (lacks handedness) and does not rotate plane-polarized light.
- **Acyl Chloride ($\ce{RCOCl}$):** The most reactive carboxylic acid derivative at the top of the carbonyl reactivity ladder.
- **Aldol Reaction:** Carbon–carbon bond-forming reaction in which an enolate attacks an aldehyde or ketone to form a $\beta$-hydroxy carbonyl (which dehydrates upon heating to an $\alpha,\beta$-unsaturated enone).
- **Alkane / Alkene / Alkyne:** Hydrocarbons containing only $\ce{C-C}$ single bonds (`-ane`), at least one $\ce{C=C}$ double bond (`-ene`), or at least one $\ce{C#C}$ triple bond (`-yne`).
- **Allylic:** The position directly adjacent to a $\ce{C=C}$ double bond ($\ce{C=C-C*}$); allylic cations, radicals, and anions are strongly stabilized by resonance.
- **Amide ($\ce{RCONH2}$):** A carbonyl bonded to nitrogen; strongly resonance-stabilized and the least reactive carboxylic acid derivative (also the peptide bond linking amino acids in proteins).
- **Anti-Markovnikov Addition:** Regioselective alkene addition where hydrogen attaches to the *more* substituted carbon and the new group ($\ce{-OH}$ or $\ce{-Br}$) lands on the *less* substituted carbon (e.g., hydroboration–oxidation or radical $\ce{HBr/ROOR}$).
- **Anti-Periplanar:** A $180^\circ$ dihedral alignment in the same plane between a breaking $\ce{C-H}$ bond and a breaking $\ce{C-LG}$ bond—strictly required for concerted $\text{E}2$ elimination.
- **ARIO (Atom, Resonance, Induction, Orbital):** The 4-step priority ladder for comparing conjugate-base stability and predicting relative acidities ($\text{p}K_a$) on sight.
- **Aromaticity:** Exceptional quantum-mechanical stability of cyclic, planar, fully conjugated rings containing Hückel's $4n + 2$ $\pi$ electrons (e.g., benzene with 6 $\pi$ electrons).
- **Axial / Equatorial:** The two bond orientations on a cyclohexane chair—axial points straight up or down parallel to the ring axis; equatorial points outward around the ring perimeter with far less steric crowding.

### B
- **Benzylic:** The carbon directly attached to a benzene ring ($\ce{Ph-C*}$); benzylic carbocations and radicals enjoy massive resonance stabilization.
- **Bromonium Ion:** A bridged 3-membered cyclic intermediate formed when $\ce{Br2}$ adds to an alkene, forcing backside *anti* addition of the second bromide.

### C
- **Carbocation ($\ce{R3C+}$):** An electron-deficient, $sp^2$-hybridized, trigonal planar carbon bearing a `+1` charge and an empty $p$ orbital. Stability: $3^\circ > 2^\circ > 1^\circ > \text{methyl}$.
- **Carbonyl ($\ce{C=O}$):** A carbon doubly bonded to oxygen; polarized ($\delta+$ on C, $\delta-$ on O) and central to aldehydes, ketones, carboxylic acids, esters, anhydrides, acyl chlorides, and amides.
- **Chair Conformation:** The strain-free, staggered 3D puckered geometry of cyclohexane in which all bond angles are $109.5^\circ$.
- **Chirality:** Geometric "handedness"—a molecule is chiral if it cannot be superimposed onto its own mirror image.
- **CIP (Cahn–Ingold–Prelog) Rules:** The atomic-number priority rules used to assign unambiguous $(R)/(S)$ configurations to chiral centers and $(E)/(Z)$ geometries to alkenes.
- **Claisen Condensation:** Base-promoted carbon–carbon bond formation between two esters yielding a $\beta$-ketoester.
- **Conformations (Conformers):** Different 3D spatial arrangements of the same molecule produced solely by rotating around single ($\sigma$) bonds.
- **Constitutional Isomers:** Molecules sharing the same molecular formula but wired with different atom-to-atom bond connectivity.
- **Curved Arrow ($\curvearrowright$):** Standard mechanism arrow tracking the movement of a **pair** of electrons from an electron source (lone pair or bond) to an electron sink (atom or new bond).

### D
- **Diastereomers:** Stereoisomers that are *not* mirror images of one another (e.g., `(2R,3R)` vs. `(2R,3S)`, or *cis* vs. *trans* alkenes); unlike enantiomers, they have different physical properties.
- **DMF / DMSO:** Polar aprotic solvents (*N,N*-dimethylformamide and dimethyl sulfoxide) that supercharge $\text{S}_\text{N}2$ reactions by leaving anionic nucleophiles unsolvated.
- **DMP (Dess–Martin Periodinane):** A mild, chromium-free hypervalent iodine oxidant that converts $1^\circ$ alcohols cleanly into aldehydes and $2^\circ$ alcohols into ketones.

### E
- **$\text{E}1$ / $\text{E}2$ (Elimination Unimolecular / Bimolecular):** Mechanisms removing a $\beta$-proton and a leaving group to form an alkene. $\text{E}2$ is one-step concerted with strong base; $\text{E}1$ goes through a two-step carbocation intermediate.
- **EAS (Electrophilic Aromatic Substitution):** The signature reaction of benzene rings in which an electrophile replaces an aromatic $\ce{-H}$ while preserving aromaticity.
- **Electrophile ($\text{E+}$):** An electron-poor atom or molecule that accepts an electron pair to form a new bond.
- **Enantiomeric Excess ($ee$):** Measure of chiral purity: $\%ee = \%\text{major} - \%\text{minor}$.
- **Enantiomers:** Non-superimposable mirror-image stereoisomers with opposite $(R)/(S)$ labels at every chiral center; identical in melting/boiling point and NMR, opposite in optical rotation and biological hand-fit.
- **Enol / Enolate:** An enol ($\ce{C=C-OH}$) is the tautomer of a carbonyl; deprotonating an $\alpha$-hydrogen produces the resonance-stabilized nucleophilic enolate anion ($\ce{C=C-O-} \longleftrightarrow \ce{^{-}C-C=O}$).
- **Epoxide (Oxirane):** A highly strained 3-membered $\ce{C-O-C}$ cyclic ether that opens readily under nucleophilic attack.

### F
- **Fischer Esterification:** Acid-catalyzed equilibrium reaction combining a carboxylic acid and an alcohol to form an ester plus water.
- **Fishhook Arrow ($\rightharpoonup$):** A half-headed curved arrow tracking the motion of a **single** unpaired electron in radical mechanisms.
- **Formal Charge:** Bookkeeping charge on an atom in a Lewis structure: $\text{valence } e^- - \text{nonbonding } e^- - \text{bonds}$.
- **Functional Group:** A specific reactive cluster of heteroatoms or $\pi$ bonds attached to a carbon skeleton that dictates a molecule's chemical behavior.

### G
- **Gauche / Anti:** Staggered Newman conformations where two bulky groups sit $60^\circ$ apart (*gauche*, mild steric clash) or $180^\circ$ apart (*anti*, lowest energy).
- **Grignard Reagent ($\ce{RMgBr}$):** Strongly nucleophilic and strongly basic organomagnesium reagent that attacks carbonyls to forge new $\ce{C-C}$ bonds (incompatible with protic $\ce{-OH/-NH/-COOH}$ groups).

### H
- **Hemiacetal:** An intermediate ($\ce{R2C(OH)(OR')}$) bearing both an $\ce{-OH}$ and an $\ce{-OR'}$ on the same carbon; cyclic sugars like D-glucose exist predominantly as hemiacetals.
- **Hofmann Product:** The *less* substituted alkene formed in an $\text{E}2$ elimination, typically favored when using a sterically bulky base such as $t\text{-}\ce{BuOK}$.
- **Hückel's Rule ($4n+2$):** Quantum rule stating a planar, fully conjugated monocyclic ring is aromatic when it contains $4n+2$ $\pi$ electrons ($2, 6, 10, 14\dots$).
- **Hybridization ($sp^3, sp^2, sp$):** Blending atomic $s$ and $p$ orbitals to yield tetrahedral ($109.5^\circ$), trigonal planar ($120^\circ$), or linear ($180^\circ$) bonding geometries.
- **Hyperconjugation:** Stabilizing donation of electron density from adjacent $\ce{C-H}$ or $\ce{C-C}$ $\sigma$ bonds into an empty $p$ orbital (carbocations) or $\pi^*$ orbital (alkenes).

### I
- **IHD (Index of Hydrogen Deficiency / Degree of Unsaturation):** Count of rings plus $\pi$ bonds in a formula: $(2C + 2 + N - H - X)/2$.
- **Imine ($\ce{R2C=NR'}$):** Nitrogen analog of an aldehyde/ketone formed with a $1^\circ$ amine under mildly acidic conditions.
- **IR (Infrared) Spectroscopy:** Analytical technique measuring covalent bond stretching vibrations (in $\text{cm}^{-1}$) to identify functional groups such as $\ce{O-H}$ and $\ce{C=O}$.
- **IUPAC (International Union of Pure and Applied Chemistry):** Global standards body defining systematic chemical nomenclature.

### K
- **Keto–Enol Tautomerism:** Rapid constitutional isomer equilibrium between a carbonyl (keto form) and its vinyl alcohol (enol form) via proton transfer.
- **Kinetic vs. Thermodynamic Control:** Kinetic control favors the product that forms *fastest* (lowest activation barrier, e.g., LDA at $-78^\circ\text{C}$); thermodynamic control favors the *most stable* product at equilibrium.

### L
- **LDA (Lithium Diisopropylamide):** A super-strong, sterically bulky nitrogen base used at $-78^\circ\text{C}$ to generate kinetic enolates cleanly.
- **Leaving Group ($\text{LG}$):** An atom or group that departs with the bonding electron pair during substitution or elimination; good leaving groups are weak bases ($\ce{I-, Br-, Cl-, TsO-, H2O}$).
- **$\ce{LiAlH4}$ (Lithium Aluminum Hydride, LAH):** Powerful, water-sensitive hydride reducing agent that reduces aldehydes, ketones, esters, carboxylic acids, and amides.
- **Lindlar's Catalyst:** A deactivated ("poisoned") palladium catalyst that reduces alkynes partway to *cis* ($Z$) alkenes without over-reducing to alkanes.

### M
- **Markovnikov's Rule:** In polar additions of $\ce{H-X}$ to unsymmetrical alkenes, $\ce{H}$ adds to the carbon with more hydrogens so the intermediate carbocation forms on the more substituted carbon.
- **$m$-CPBA (*meta*-Chloroperoxybenzoic Acid):** Standard peroxyacid reagent that converts alkenes cleanly into epoxides via *syn* addition.
- **Meso Compound:** An achiral molecule that contains two or more stereocenters yet possesses an internal plane of symmetry making it superimposable on its own mirror image.
- **Micelle:** Spherical cluster of amphiphilic soap or surfactant molecules in water with nonpolar hydrocarbon tails tucked inside and polar ionic heads facing outward.
- **MS (Mass Spectrometry):** Technique ionizing molecules to measure molecular weight ($M^+$), isotope patterns ($\ce{Cl/Br}$), and structural fragment masses ($m/z$).

### N
- **$\ce{NaBH4}$ (Sodium Borohydride):** Mild, selective hydride donor that reduces aldehydes and ketones to alcohols while leaving esters and carboxylic acids untouched.
- **Newman Projection:** End-on visualization looking straight down a $\ce{C-C}$ single bond to inspect staggered, eclipsed, *gauche*, and *anti* torsional relationships.
- **NMR (Nuclear Magnetic Resonance) Spectroscopy:** Magnetic radio-frequency spectroscopy mapping unique proton ($^1\text{H}$) and carbon ($^{13}\text{C}$) environments, chemical shifts ($\delta$), integrations, and neighbor $n+1$ splitting.
- **Nucleophile ($\text{Nu:}$):** An electron-rich donor with a lone pair or $\pi$ bond that forms a new bond to an electrophilic carbon.
- **Nucleophilic Acyl Substitution:** Two-step addition–elimination mechanism (via a tetrahedral intermediate) converting one carboxylic acid derivative into another.

### O
- **Ortho / Meta / Para:** Relative 1,2 (*ortho*), 1,3 (*meta*), and 1,4 (*para*) substituent positions around a disubstituted benzene ring.
- **Ozonolysis ($\ce{O3}$, then DMS):** Oxidative cleavage slicing a $\ce{C=C}$ double bond completely into two $\ce{C=O}$ carbonyl fragments.

### P
- **PCC (Pyridinium Chlorochromate):** Anhydrous chromium oxidant that oxidizes $1^\circ$ alcohols cleanly to aldehydes without over-oxidizing to carboxylic acids.
- **$\text{p}K_a$:** Logarithmic scale of acid strength ($\text{p}K_a = -\log_{10} K_a$); lower $\text{p}K_a$ indicates a stronger acid.
- **Polymer / Monomer:** A macromolecule (polymer) constructed by covalently chaining thousands of repeating small molecular units (monomers).

### R
- **Racemic Mixture (Racemate):** A 50:50 mixture of $(R)$ and $(S)$ enantiomers that shows zero net optical rotation ($[\alpha] = 0^\circ$).
- **Radical ($\ce{R\cdot}$):** A reactive species carrying an unpaired valence electron; reacts via initiation, propagation, and termination chain steps.
- **Resonance / Resonance Hybrid:** Delocalization of $\pi$ or lone-pair electrons across multiple overlapping $p$ orbitals; the true molecule is a single unchanging hybrid of its drawn resonance contributors.
- **Retrosynthesis ($\Longrightarrow$):** Planning a multi-step synthesis backward from the target molecule by identifying strategic bond disconnections.
- **$R_f$ (Retention Factor):** Dimensionless chromatography ratio of spot travel distance divided by solvent-front travel distance ($0 \le R_f \le 1$).

### S
- **Saponification:** Base-promoted hydrolysis of esters (such as triglycerides) with $\ce{NaOH}$ to yield alcohols and carboxylate salts (soap).
- **Skeletal (Line-Angle) Structure:** Standard organic shorthand drawing carbon chains as zigzags where vertices/endpoints are carbons and $\ce{C-H}$ hydrogens are implied.
- **SMILES (Simplified Molecular Input Line Entry System):** Compact plain-text notation encoding molecular graphs for computers and databases (e.g., `CCO` for ethanol).
- **$\text{S}_\text{N}1$ / $\text{S}_\text{N}2$:** Nucleophilic substitution pathways. $\text{S}_\text{N}2$ is concerted one-step backside attack with Walden inversion; $\text{S}_\text{N}1$ is a two-step carbocation pathway giving racemization.
- **Steric Hindrance:** Physical crowding of bulky electron clouds around a reactive center that slows backside attack ($\text{S}_\text{N}2$) or raises conformational energy.
- **Syn / Anti Addition:** Stereochemical outcomes where two new atoms add to the *same* face (*syn*) or *opposite* faces (*anti*) of a $\pi$ bond.

### T
- **TMS (Tetramethylsilane, $\ce{(CH3)4Si}$):** Universal NMR chemical-shift reference standard defined as $\delta = 0.00\ \text{ppm}$.
- **Tosylate ($\ce{-OTs}$):** *p*-Toluenesulfonate ester made from an alcohol and $\ce{TsCl}$; converts a terrible $\ce{-OH}$ leaving group into a superb leaving group with retention of stereochemistry.

### W–Z
- **Walden Inversion:** The $100\%$ umbrella-like flip of stereochemistry at a tetrahedral carbon during backside $\text{S}_\text{N}2$ attack.
- **Williamson Ether Synthesis:** $\text{S}_\text{N}2$ reaction of an alkoxide ($\ce{RO-}$) with a methyl or $1^\circ$ alkyl halide to build an ether.
- **Wittig Reaction:** Reaction of an aldehyde or ketone with a phosphorus ylide ($\ce{Ph3P=CR2}$) to form an alkene with exact double-bond placement.
- **Zaitsev's Rule:** Elimination reactions with small bases (or $\text{E}1$) preferentially produce the *more* substituted, thermodynamically more stable alkene.
- **Zwitterion:** A dipolar molecule carrying both a positive and a negative formal charge simultaneously (overall neutral), such as an amino acid at physiological pH ($\ce{^{+}H3N-CHR-COO-}$).

---

## Appendix C: Where to Learn More

You now have the "Pro Enough" map of organic chemistry. When you want deeper worked problems, full two-semester textbooks, or real spectral datasets, these trusted, real-world resources are the gold standard:

### Books Worth Putting on Your Shelf
- ***Organic Chemistry as a Second Language: First Semester Topics* & *Second Semester Topics* (David R. Klein):** Widely regarded as the single best student companion ever written for organic chemistry—focused relentlessly on resonance, ARIO, curved arrows, and pattern-building exercises.
- ***Organic Chemistry* (Jonathan Clayden, Nick Greeves, and Stuart Warren, Oxford University Press):** The beloved university classic that teaches organic chemistry entirely through mechanism and orbital intuition rather than functional-group memorization.
- ***Organic Chemistry*, 10th Edition (John McMurry — Free on OpenStax, `openstax.org/details/books/organic-chemistry`):** A complete, peer-reviewed, legally free two-semester textbook with crystal-clear full-color diagrams and hundreds of worked problems.
- ***Pushing Electrons* (Daniel P. Weeks):** A short, focused workbook dedicated entirely to turning Lewis structures, resonance, and curved arrows into muscle memory.

### Free Websites, Databases & 3D Tools
- **Master Organic Chemistry (`masterorganicchemistry.com`):** James Ashenhurst's massive library of plain-English study guides, reaction summaries, $\text{p}K_a$ tables, and spectroscopy walkthroughs.
- **Chemistry LibreTexts (`chem.libretexts.org`):** Open-access university lecture modules covering every topic from Newman projections to advanced NMR.
- **MolView (`molview.org`):** Free, browser-based 2D-to-3D molecular sketcher and interactive 3D viewer—great for inspecting chirality, ring flips, and real pharmaceuticals.
- **PubChem (`pubchem.ncbi.nlm.nih.gov`):** The NIH's free public database of over 100 million molecules, complete with interactive 3D conformers, SMILES strings, Safety Data Sheets, and experimental spectra.
- **SDBS — Spectral Database for Organic Compounds (`sdbs.db.aist.go.jp`):** Japan's AIST free reference collection of real experimental IR, MS, $^1\text{H}$ NMR, and $^{13}\text{C}$ NMR spectra for tens of thousands of real molecules.

### Great YouTube Channels for Organic Chemistry
- **The Organic Chemistry Tutor:** Clear, methodical step-by-step practice problem walkthroughs covering naming, stereochemistry, $\text{S}_\text{N}/\text{E}$ decisions, synthesis, and NMR.
- **Professor Dave Explains:** Concise, well-animated conceptual primers across the entire organic chemistry sequence.
- **Leah4sci:** Focused visual tricks and shortcuts for curved arrows, chair flips, $R/S$ stereochemistry, and synthesis maps.

### Companion Guides in the Pro Enough Series
- ***The "Pro Enough" Guide to Chemistry*:** General chemistry fundamentals—atoms, electronegativity, stoichiometry, thermodynamics, equilibrium, and acid-base pH.
- ***The "Pro Enough" Guide to Quantum Mechanics*:** Deeper intuition for orbitals, wavefunctions, and why delocalized electrons lower energy.

---

## Appendix D: Answers to the Try It Yourself Problems

- **§1:** Look for `-ol` (alcohols like cetyl alcohol, menthol, glycerol), `-ate` (esters/salts like ethyl acetate, sodium benzoate), `-ic acid` (carboxylic acids like citric acid, salicylic acid), `-one` (ketones like acetone), `-ene` (alkenes/aromatics like limonene).
- **§2:** (1) Propane: all three carbons are **$sp^3$** ($109.5^\circ$). (2) Propene: C1 and C2 (the $\ce{C=C}$ carbons) are **$sp^2$** ($120^\circ$); C3 ($\ce{-CH3}$) is **$sp^3$** ($109.5^\circ$). (3) Acetonitrile: $\ce{CH3}$ carbon is **$sp^3$** ($109.5^\circ$); $\ce{-C#N}$ carbon is **$sp$** ($180^\circ$).
- **§3:** (1) Cyclohexene has 6 vertices: two alkene carbons with 1 H each ($2$) + four ring $\ce{CH2}$ carbons with 2 H each ($8$) = **$\ce{C6H10}$**. (2) Isopropanol: a 3-carbon "V" zigzag with an `-OH` sprouting up from the middle vertex; 2-methylbutane: a 4-carbon zigzag with one methyl line branching off C2.
- **§4:** Vanillin contains four functional groups: an **aromatic (benzene) ring**, a **phenol (alcohol, $\ce{-OH}$)**, an **ether ($\ce{-OCH3}$)**, and an **aldehyde ($\ce{-CHO}$)**.
- **§5:** (1) 3-ethyl-2-methylhexane: 6-carbon zigzag with a 1-carbon methyl on C2 and a 2-carbon ethyl on C3; 4-chloropent-2-ene: 5-carbon zigzag with a double bond between C2–C3 and a `-Cl` on C4. (2) Longest chain with ketone has 5 carbons, numbered from the right to give ketone C3 (and methyl C2): **2-methylpentan-3-one**.
- **§6:** (1) Push a lone pair from $\ce{O-}$ down into the $\ce{C-O}$ bond and push the $\ce{C=C}$ $\pi$ bond onto the terminal $\ce{CH2}$ carbon. **Major contributor:** $\ce{CH2=CH-O-}$ because the negative charge sits on the more electronegative **oxygen** rather than carbon. (2) Illegal because carbon in $\ce{CH3-OH}$ already has 4 bonds (three $\ce{C-H}$ + one $\ce{C-O}$)—pushing oxygen's lone pair in would create an impossible 5-bonded ("Texas") carbon with 10 valence electrons!
- **§7:** (1) $\ce{CH3CH2SH} > \ce{CH3CH2OH}$ (**Atom — size**, S is larger and more polarizable than O). (2) $\ce{Cl3CCOOH} > \ce{CH3COOH}$ (**Induction** — three electronegative chlorines withdraw electron density). (3) Acetone > propane (**Resonance** — acetone's enolate delocalizes the negative charge onto oxygen). (4) $\ce{NaHCO3}$ ($\text{p}K_a\ \ce{H2CO3} \approx 6.4$) **deprotonates carboxylic acids** ($5 < 6.4$), but **cannot deprotonate alcohols** ($16 > 6.4$).
- **§8:** Lowest-energy staggered conformation puts the back $\ce{-CH3}$ nestled between one front $\ce{-CH3}$ and the front $\ce{-H}$ (anti to the other front $\ce{-CH3}$)—it still unavoidably has **1 *gauche* $\ce{CH3-CH3}$ interaction** ($3.8\ \text{kJ/mol}$).
- **§9:** (1) **Yes!** In *trans*-1,4-dimethylcyclohexane, one ring chair puts **both** methyls equatorial (C1 up-eq, C4 down-eq)—zero 1,3-diaxial clashes! (2) In *cis*-1,4-dimethylcyclohexane, one methyl is always axial and the other equatorial (swapping roles on flip, equal energy). Therefore, ***trans*-1,4-dimethylcyclohexane** is more stable overall.
- **§10:** (1) Priority order: **1:** $\ce{-NH2}$ (N = 7) > **2:** $\ce{-CHO}$ (C bonded to O, O, H) > **3:** $\ce{-CH2OH}$ (C bonded to O, H, H) > **4:** $\ce{-CH2CH3}$ (C bonded to C, H, H). (2) Priorities on L-alanine: 1 = $\ce{-NH2}$ (up), 2 = $\ce{-COOH}$ (lower-left), 3 = $\ce{-CH3}$ (lower-right), 4 = $\ce{-H}$ (back dash). Tracing 1 → 2 → 3 goes **counterclockwise = $(S)$**!
- **§11:** (1) **Diastereomers** (one center stayed `2R`, the other flipped `3R` → `3S`); `(2R,3S)-2,3-dibromobutane` has an internal mirror plane, making it an achiral **meso compound**. (2) On C1, **$\ce{-Br}$** ($Z=35$) beats $\ce{-Cl}$ ($Z=17$); on C2, **$\ce{-CH2CH3}$** beats $\ce{-CH3}$. Since both #1 priorities are on the **same side**, it is **$(Z)$**!
- **§12:** (1) $\%ee = (52.8 / 66) \times 100\% = \mathbf{80\%\,ee}$. (2) The remaining $20\%$ is racemic ($10\%$ each), so the batch is **$90\%$ $(S)$-naproxen** and **$10\%$ $(R)$-naproxen**.
- **§13:** (1) Nucleophile: $\ce{CN-}$; Electrophile: the $\ce{-CH2-}$ carbon of $\ce{CH3CH2-Br}$; Leaving group: $\ce{Br-}$; Spectator ion: $\ce{Na+}$. (2) **Yes!** A **1,2-methyl shift** slides one $\ce{-CH3}$ over from the quaternary carbon to produce the much more stable **$3^\circ$ carbocation** $\ce{(CH3)2\overset{+}{C}-CH(CH3)2}$!
- **§14:** (1) **$\text{S}_\text{N}2$** ($2^\circ$ halide + strong nucleophile/weak base $\ce{HS-}$ + polar aprotic DMSO) → Walden inversion gives **$(S)$-2-butanethiol**. (2) **$\text{S}_\text{N}1$** ($3^\circ$ halide + weak polar protic solvent); doubling ethanol barely changes rate because ethanol is not involved in the slow rate-determining Step 1 ($\text{Rate} = k[\text{R–Br}]$).
- **§15:** (1) Small base $\ce{NaOEt}$ gives **2-methylbut-2-ene** (**Zaitsev**, trisubstituted alkene). (2) Bulky base $t\text{-}\ce{BuOK}$ gives **2-methylbut-1-ene** (**Hofmann**, disubstituted terminal alkene).
- **§16:** (1) **$\text{S}_\text{N}2$** → hexanenitrile ($\ce{CH3(CH2)4CN}$). (2) **$\text{E}2$ (Hofmann)** → pent-1-ene. (3) **$\text{E}2$** → propene. (4) **$\text{S}_\text{N}1$** major (minor $\text{E}1$) → 2-methoxy-2-methylbutane.
- **§17:** (1) Anti-Markovnikov *syn* addition gives ***trans*-2-methylcyclohexanol** (racemic mix of enantiomers where $\ce{-OH}$ and $\ce{-CH3}$ end up *trans* because $\ce{-H}$ and $\ce{-OH}$ added *syn*!). (2) *Anti* addition gives ***trans*-1,2-dibromo-1-methylcyclohexane** (racemic). (3) Ozonolysis opens the ring cleanly to **6-oxoheptanal** ($\ce{CH3-C(=O)-(CH2)4-CHO}$).
- **§18:** **1-Bromo-1-methylcyclopentane** (at the single **$3^\circ$ carbon**!). $\ce{Cl2}$ is indiscriminate and would give a messy mixture of chlorinated isomers at every carbon on the ring and methyl group.
- **§19:** **Route A works cleanly** because $\ce{CH3-I}$ is an unhindered methyl halide undergoing fast $\text{S}_\text{N}2$! Route B fails because $\ce{(CH3)3C-Br}$ is $3^\circ$—strong base $\ce{CH3O-}$ runs **$\text{E}2$ elimination** instead, producing 2-methylpropene gas!
- **§20:** (1) **Yes, aromatic!** Cyclic, planar, every carbon has a $p$ orbital, and $4 + 2 = \mathbf{6}$ $\pi$ electrons ($4n+2$ for $n=1$). (2) Toluene ($\ce{-CH3}$ = activator) nitrates **ortho/para** (giving 2- and 4-nitrotoluene); acetophenone ($\ce{-COCH3}$ = deactivator) nitrates **meta** (3-nitroacetophenone).
- **§21:** Route 1: **Benzaldehyde ($\ce{Ph-CHO}$) + $\ce{CH3MgBr}$** (then $\ce{H3O+}$). Route 2: **Acetaldehyde ($\ce{CH3-CHO}$) + $\ce{PhMgBr}$** (then $\ce{H3O+}$).
- **§22:** (1) **Direct / downhill** (acyl chloride → amide, easy!). (2) **Fails / uphill** (amide is at the very bottom; $\ce{Cl-}$ cannot kick out $\ce{NH2-}$). (3) **Direct / downhill** (anhydride → ester, smooth!).
- **§23:** (1) Aldol addition: **$\ce{CH3-CH(OH)-CH2-CHO}$** (3-hydroxybutanal). (2) Aldol condensation (loss of $\ce{H2O}$): **$\ce{CH3-CH=CH-CHO}$** (but-2-enal).
- **§24:** Methyl propanoate ($\ce{CH3-CH2-C(=O)-O-CH3}$) shows **3 signals**: $\delta \approx 3.7$ (**singlet, 3H**, $\ce{-OCH3}$), $\delta \approx 2.3$ (**quartet, 2H**, $\ce{-CH2-C=O}$), and $\delta \approx 1.1$ (**triplet, 3H**, $\ce{CH3-CH2-}$). Instant distinction: in methyl propanoate, the **3H singlet** is shifted downfield to $\sim 3.7$ (attached to O) and the **2H quartet** sits up near $\sim 2.3$—exact opposite of ethyl acetate!
- **§25:** Naproxen ($\ce{C14H14O3}$): $\text{IHD} = (2(14) + 2 - 14)/2 = \mathbf{8}$ (2 fused aromatic rings = 7 IHD + 1 acid $\ce{C=O}$ = 8!). Since its $\text{p}K_a\ (4.2) < 6.4$, **yes**, it deprotonates and dissolves cleanly in aqueous $\ce{NaHCO3}$!
- **§26:** **Step 1 (Friedel–Crafts acylation):** Benzene + $\ce{CH3COCl / AlCl3}$ → acetophenone ($\ce{Ph-C(=O)CH3}$). **Step 2 (Hydride reduction):** $\ce{NaBH4}$ in $\ce{CH3OH}$ (or $\ce{LiAlH4}$ then $\ce{H3O+}$) → 1-phenylethanol!
- **§27:** $\text{IHD} = (2(3) + 2 - 6)/2 = 1$ (ketone $\ce{C=O}$ at $1715\ \text{cm}^{-1}$). One single 6H singlet means two completely symmetric $\ce{CH3}$ groups flanking the carbonyl: **acetone ($\ce{CH3-C(=O)-CH3}$)**!
- **§28:** **Isopropyl acetate ($\ce{CH3-C(=O)-O-CH(CH3)2}$)**! The **1H septet shifted all the way downfield to $\delta\ 5.00\ \text{ppm}$** proves the isopropyl $\ce{-CH-}$ is bonded directly to the ester oxygen, while the 3H singlet at $\delta\ 2.04$ sits on the carbonyl.
- **§29:** Blue dye $R_f = 6.4 / 8.0 = \mathbf{0.80}$; red dye $R_f = 2.8 / 8.0 = \mathbf{0.35}$. Because water is the polar mobile phase, the **blue dye** (higher $R_f$) travels farther and interacts more favorably with water than with the cellulose fibers.
- **§30:** Caffeine's fused bicyclic purine-like core is **completely flat (planar)**! Its ring nitrogens re-hybridize to **$sp^2$** so their lone pairs delocalize by resonance into the adjacent carbonyls and aromatic $\pi$ system.
- **§31:** `#1 PET` = **condensation** (polyester); `#2 HDPE`, `#5 PP`, `#6 PS` = **addition** (chain-growth alkene polymers).
- **§32:** *Cis* ($Z$) double bonds in olive oil's oleic acid put rigid $30^\circ$ kinks in the hydrocarbon chains, preventing them from packing closely together—weakening London dispersion forces so olive oil melts below room temperature. Straight saturated chains in butter stack neatly like firewood, maximizing dispersion forces so butter stays solid!
- **§33:** (1) `CC(=O)C` = **acetone** (propan-2-one). (2) `CCO` = **ethanol**.
- **§34:** (1) **Acid-base clash!** The unprotected $\ce{-OH}$ proton immediately destroys the Grignard reagent as soon as it forms. (2) **Forgotten Walden inversion!** $\text{S}_\text{N}2$ on $(R)$-2-chlorobutane flips the stereocenter to **$(S)$-2-methylbutanenitrile** (since CIP priority order stays identical: $\ce{-CN}$ replaces $\ce{-Cl}$ as #1). (3) **Backward curved arrow!** Electrons start on the oxygen lone pair of water and point *to* $\ce{H+}$, never the reverse.

---

### One Final Rule of Being "Pro Enough"

Organic chemistry only feels scary when you try to memorize it as 400 disconnected facts. Treat every molecule like a puzzle of electron density, 3D shape, and leaving groups—count your bonds, check your $\text{p}K_a$ values, verify your arrows, and let the patterns do the heavy lifting. You've got this.

---

*© 2026 Sam Posten, ProEnough LLC. This guide is free to read, print, share, and adapt under the [Creative Commons Attribution-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-sa/4.0/) (CC BY-SA 4.0): credit "Sam Posten, ProEnough LLC (proenough.com)" and share any adapted versions under the same license. Latest edition and source: [proenough.com/guides](https://proenough.com/guides/) · [github.com/sposten/OrganicChemistryPE](https://github.com/sposten/OrganicChemistryPE)*
