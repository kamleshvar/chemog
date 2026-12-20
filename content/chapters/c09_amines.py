CHAPTER = {
    "slug": "amines",
    "number": 9,
    "unit_label": "Unit IX",
    "title": "Amines",
    "marks": 6,
    "minutes": 15,
    "accent": "#087ea4",
    "tagline": "The smell of a fish left out too long is a tiny nitrogen compound, the same kind of nitrogen that turns an azo dye brilliant orange.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="An amine nitrogen with a lone pair and bonds to hydrogen and an alkyl group">
  <circle cx="120" cy="122" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <line x1="98" y1="146" x2="64" y2="178" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
  <line x1="142" y1="146" x2="176" y2="178" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
  <line x1="120" y1="94" x2="120" y2="66" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
  <circle cx="120" cy="122" r="38" fill="#e6ff4d"/>
  <text x="120" y="136" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="46" font-weight="700" fill="#0f1b2d">N</text>
  <circle cx="50" cy="192" r="21" fill="rgba(255,255,255,0.16)" stroke="#fff" stroke-width="5"/>
  <text x="50" y="200" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="24" font-weight="700" fill="#fff">H</text>
  <circle cx="190" cy="192" r="21" fill="rgba(255,255,255,0.16)" stroke="#fff" stroke-width="5"/>
  <text x="190" y="200" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="24" font-weight="700" fill="#fff">H</text>
  <circle cx="120" cy="44" r="22" fill="#fff"/>
  <text x="120" y="52" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="24" font-weight="700" fill="#0f1b2d">R</text>
  <circle cx="98" cy="64" r="4.5" fill="#e6ff4d"/>
  <circle cx="110" cy="55" r="4.5" fill="#e6ff4d"/>
  <path d="M196 34 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M36 64 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
</svg>''',
    "hook": [
        "Leave a piece of fish on the counter for a day and the smell changes from fresh to sharp and ammoniacal. The culprit is a family of small amines — ammonia-like molecules in which one, two or three hydrogens have been replaced by carbon groups. The same nitrogen that makes them smell is also the atom that makes them basic, nucleophilic and, in the right hands, a superb handle for building dyes and drugs.",
        "Amines are where nitrogen meets organic chemistry. Their lone pair lets them grab a proton, attack an acid chloride, or condense with a carbonyl group; and once that lone pair is converted into a diazonium ion, it can be swapped for chlorine, fluorine, hydroxyl, iodine or a whole azo dye. Learn to follow that lone pair, and you can predict almost everything the chapter asks.",
    ],
    "objectives": [
        "classify amines as primary, secondary, tertiary or quaternary and name them by common and IUPAC systems",
        "prepare amines by reduction of nitro compounds and nitriles, ammonolysis, Gabriel synthesis and Hofmann bromamide degradation",
        "explain the basicity of amines in the gas phase and in aqueous solution, and account for substituent effects in aromatic amines",
        "describe acylation, the carbylamine test, the Hinsberg test and reactions with nitrous acid, and explain the directed substitution of aniline",
        "prepare diazonium salts and use them to make aryl halides, phenols, benzene and azo dyes",
    ],
    "sections": [
        {
            "id": "structure-and-classification",
            "kicker": "9.1",
            "title": "Amines: structure, names and physical behaviour",
            "blocks": [
                {"t": "p", "h": r"<b>Amines</b> are regarded as alkyl or aryl derivatives of ammonia, formed by replacing one or more of its hydrogen atoms by hydrocarbon groups. The nitrogen atom in an amine is sp³ hybridised and pyramidal, with one <b>lone pair</b> occupying the fourth corner of the tetrahedron. In ammonia the H–N–H angle is about 107°; the angles change slightly from amine to amine, but the important feature is unchanged: the lone pair is available for bonding, so amines are both basic and nucleophilic."},
                {"t": "fig", "cap": r"Classification of amines by the number of hydrocarbon groups attached to nitrogen. Primary, secondary and tertiary amines still carry a lone pair on nitrogen (two, one and no N–H hydrogens respectively); a quaternary ammonium salt has four groups and no lone pair.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Classification of amines as primary, secondary, tertiary and quaternary">
  <defs>
    <marker id="c09-tree" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="currentColor"/>
    </marker>
  </defs>
  <rect x="190" y="16" width="260" height="46" rx="14" class="accfill"/>
  <text x="320" y="38" text-anchor="middle" class="lbl">Amines: R replaces H of NH₃</text>
  <text x="320" y="54" text-anchor="middle" class="lbl-s">one lone pair on nitrogen</text>
  <line x1="320" y1="62" x2="320" y2="84" class="line"/>
  <line x1="80" y1="84" x2="560" y2="84" class="line"/>
  <line x1="80" y1="84" x2="80" y2="104" class="line" marker-end="url(#c09-tree)"/>
  <line x1="240" y1="84" x2="240" y2="104" class="line" marker-end="url(#c09-tree)"/>
  <line x1="400" y1="84" x2="400" y2="104" class="line" marker-end="url(#c09-tree)"/>
  <line x1="560" y1="84" x2="560" y2="104" class="line" marker-end="url(#c09-tree)"/>
  <rect x="10" y="106" width="140" height="164" rx="14" class="paper"/>
  <rect x="170" y="106" width="140" height="164" rx="14" class="paper"/>
  <rect x="330" y="106" width="140" height="164" rx="14" class="paper"/>
  <rect x="490" y="106" width="140" height="164" rx="14" class="paper"/>
  <rect x="10" y="106" width="140" height="36" rx="14" class="accfill"/>
  <rect x="170" y="106" width="140" height="36" rx="14" class="accfill"/>
  <rect x="330" y="106" width="140" height="36" rx="14" class="accfill"/>
  <rect x="490" y="106" width="140" height="36" rx="14" class="accfill"/>
  <text x="80" y="130" text-anchor="middle" class="lbl">1° amine</text>
  <text x="240" y="130" text-anchor="middle" class="lbl">2° amine</text>
  <text x="400" y="130" text-anchor="middle" class="lbl">3° amine</text>
  <text x="560" y="130" text-anchor="middle" class="lbl">4° salt</text>
  <text x="80" y="172" text-anchor="middle" class="math">RNH₂</text>
  <text x="240" y="172" text-anchor="middle" class="math">R₂NH</text>
  <text x="400" y="172" text-anchor="middle" class="math">R₃N</text>
  <text x="560" y="172" text-anchor="middle" class="math">R₄N⁺X⁻</text>
  <text x="80" y="204" text-anchor="middle" class="lbl-s">CH₃NH₂</text>
  <text x="240" y="204" text-anchor="middle" class="lbl-s">(CH₃)₂NH</text>
  <text x="400" y="204" text-anchor="middle" class="lbl-s">(CH₃)₃N</text>
  <text x="560" y="204" text-anchor="middle" class="lbl-s">(CH₃)₄N⁺Br⁻</text>
  <text x="80" y="228" text-anchor="middle" class="note">2 N–H bonds</text>
  <text x="240" y="228" text-anchor="middle" class="note">1 N–H bond</text>
  <text x="400" y="228" text-anchor="middle" class="note">no N–H bond</text>
  <text x="560" y="228" text-anchor="middle" class="note">no lone pair</text>
  <text x="80" y="252" text-anchor="middle" class="lbl-s">methanamine</text>
  <text x="240" y="252" text-anchor="middle" class="lbl-s">dimethanamine</text>
  <text x="400" y="252" text-anchor="middle" class="lbl-s">trimethanamine</text>
  <text x="560" y="252" text-anchor="middle" class="lbl-s">quaternary salt</text>
  <text x="320" y="302" text-anchor="middle" class="lbl">1°, 2° and 3° amines are basic; quaternary ammonium salts are not</text>
  <text x="320" y="324" text-anchor="middle" class="note">1° = −NH₂ (amino), 2° = −NH− (imino), 3° = −N&lt; (tertiary nitrogen)</text>
</svg>'''},
                {"t": "p", "h": r"<b>Nomenclature.</b> Common names are made by naming the alkyl or aryl groups attached to nitrogen and adding <em>-amine</em>: $\ce{CH3NH2}$ is methylamine, $\ce{C6H5NH2}$ is aniline, and $\ce{C6H5NHCH3}$ is N-methylaniline. In the IUPAC system the parent alkane loses its final <em>-e</em> and takes <em>-amine</em>: methanamine, ethanamine, benzenamine (aniline is still accepted). For secondary and tertiary amines the parent chain is the longest carbon chain on nitrogen and the other groups are indicated by <em>N</em>-prefixes: $\ce{CH3NHCH2CH3}$ is N-methylethanamine, and $\ce{(CH3)3N}$ is N,N-dimethylmethanamine."},
                {"t": "p", "h": r"<b>Isomerism.</b> Amines show chain, position, functional and metameric isomerism. The four compounds of formula $\ce{C3H9N}$ are propan-1-amine and propan-2-amine (position isomers), N-methylethanamine (a secondary amine) and N,N-dimethylmethanamine (a tertiary amine). Metamerism appears in secondary amines such as diethylamine, $\ce{(C2H5)2NH}$, and N-methylpropan-1-amine, $\ce{CH3NHCH2CH2CH3}$, both $\ce{C4H11N}$, because the number of carbon atoms on each side of the nitrogen differs."},
                {"t": "p", "h": r"<b>Physical properties.</b> Primary and secondary amines form intermolecular hydrogen bonds of the $\ce{N-H...N}$ type, whereas tertiary amines have no N–H bond and cannot. Consequently a primary amine boils higher than isomeric secondary and tertiary amines, and all amines boil higher than alkanes of comparable molar mass. Their boiling points are still lower than those of alcohols, because nitrogen is less electronegative than oxygen and $\ce{N-H...N}$ hydrogen bonds are weaker than $\ce{O-H...O}$ bonds: ethanol boils at 351 K, while ethanamine boils near 290 K. Lower aliphatic amines dissolve readily in water, forming $\ce{N-H...O}$ hydrogen bonds with it; solubility falls as the hydrocarbon chain grows. Aniline is only slightly soluble in water but miscible with many organic solvents, and it boils at 457 K because of its stronger intermolecular hydrogen bonding and higher molar mass."},
                {"t": "tip", "title": "Exam tip: boiling-point order in one line", "h": r"For compounds of similar molar mass: <b>alcohol &gt; primary or secondary amine &gt; tertiary amine &gt; alkane</b>. The more N–H bonds a molecule can offer for hydrogen bonding, the higher it boils; a tertiary amine, with no N–H, cannot hydrogen-bond with its own kind."},
                {"t": "warn", "title": "Common slip", "h": r"In $\ce{CH3NHCH2CH3}$ the longest chain on nitrogen has two carbons, so the parent is ethanamine and the remaining $\ce{CH3}$ is an <b>N-methyl</b> substituent: N-methylethanamine. Do not confuse it with diethylamine, which has two ethyl groups and formula $\ce{C4H11N}$. Also, 1°, 2° and 3° here refer to the number of <em>carbon groups</em> on nitrogen, not to the position of the amino group along a chain."},
                {"t": "check", "q": r"Which of the four isomeric amines of formula $\ce{C3H9N}$ has the lowest boiling point?", "opts": ["Propan-1-amine", "Propan-2-amine", "N-Methylethanamine", "N,N-Dimethylmethanamine"], "ans": 3, "why": r"N,N-Dimethylmethanamine (trimethylamine) is a tertiary amine with no N–H bond, so it cannot form intermolecular $\ce{N-H...N}$ hydrogen bonds. The two primary amines and the secondary amine all have at least one N–H and boil higher."},
            ],
        },
        {
            "id": "preparation-of-amines",
            "kicker": "9.2",
            "title": "Making amines: five routes with different habits",
            "blocks": [
                {"t": "p", "h": r"Amines can be made by reduction of a nitrogen compound that is already present, or by replacing a halogen on carbon with nitrogen. The method you choose depends on whether you want a primary, secondary or tertiary amine, and on whether the carbon skeleton is aliphatic or aromatic."},
                {"t": "table", "head": ["Method", "Starting material", "Reagent and conditions", "Product", "Point to remember"], "rows": [
                    ["Reduction of nitro compounds", r"$\ce{RNO2}$ or $\ce{C6H5NO2}$", r"$\ce{H2/Pd}$ or $\ce{Sn/HCl}$ or $\ce{Fe/HCl}$", "Primary amine", "Nitrobenzene gives aniline; the product is isolated after adding NaOH"],
                    ["Ammonolysis of alkyl halides", r"$\ce{RX}$", r"Excess $\ce{NH3}$, ethanol, heat in a sealed tube", "Primary amine (mainly), with 2°/3° amine and quaternary salt", "A mixture forms because the amine is more nucleophilic than ammonia"],
                    ["Gabriel phthalimide synthesis", "Phthalimide + KOH, then RX", "Aqueous NaOH or hydrazine for hydrolysis", "Pure primary aliphatic amine", "Aryl halides do not react, so aromatic amines cannot be made this way"],
                    ["Hofmann bromamide degradation", r"$\ce{RCONH2}$", r"$\ce{Br2}$ in aqueous or alcoholic NaOH", "Primary amine with one carbon less", "The carbonyl carbon is lost as carbonate"],
                    ["Reduction of nitriles or amides", r"$\ce{RCN}$ or $\ce{RCONH2}$", r"$\ce{LiAlH4}$ or $\ce{Na/C2H5OH}$", "Primary amine", "Nitrile route adds one carbon relative to the alkyl halide"],
                ], "cap": "Five routes, five different carbon balances: ammonolysis keeps the carbon skeleton, Gabriel keeps it, Hofmann removes one carbon, and the nitrile route adds one."},
                {"t": "p", "h": r"<b>Reduction of nitro compounds.</b> A nitro group is reduced cleanly to an amino group: $\ce{C6H5NO2 + 6[H] -> C6H5NH2 + 2H2O}$. In the laboratory, tin and hydrochloric acid or iron and hydrochloric acid are commonly used; the anilinium chloride first formed is treated with NaOH to liberate the free amine. Catalytic hydrogenation over palladium or nickel also works, and iron scrap in acid is the industrial route to aniline."},
                {"t": "p", "h": r"<b>Ammonolysis of alkyl halides.</b> Ammonia attacks the carbon of an alkyl halide in a nucleophilic substitution: $\ce{RX + 2NH3 -> RNH2 + NH4X}$. The difficulty is that the primary amine produced is itself nucleophilic — often more so than ammonia — so it reacts further with alkyl halide to give a secondary amine, then a tertiary amine and finally a quaternary ammonium salt. The outcome is a mixture. Using a <b>large excess of ammonia</b> makes the probability of an amine molecule meeting a molecule of ammonia much greater than meeting an alkyl halide again, so the primary amine predominates. This route is less useful for aromatic amines because aryl halides are unreactive towards nucleophilic substitution."},
                {"t": "p", "h": r"<b>Gabriel phthalimide synthesis.</b> Phthalimide is treated with KOH to give potassium phthalimide, whose nitrogen is a good nucleophile. Reaction with an alkyl halide gives N-alkylphthalimide, which is hydrolysed with aqueous NaOH (or with hydrazine) to the primary amine and potassium phthalate: $\ce{C6H4(CO)2NH + KOH -> C6H4(CO)2NK + H2O}$, then $\ce{C6H4(CO)2NK + RX -> C6H4(CO)2NR + KX}$, and $\ce{C6H4(CO)2NR + 2NaOH -> RNH2 + C6H4(COONa)2}$. The nitrogen of phthalimide has only one hydrogen, so it can be alkylated only once; secondary and tertiary amines are never formed. The limitation is equally clear: an aryl halide such as bromobenzene does not undergo the substitution, so aniline cannot be obtained this way."},
                {"t": "p", "h": r"<b>Hofmann bromamide degradation.</b> An amide is treated with bromine in aqueous or alcoholic NaOH: $\ce{RCONH2 + Br2 + 4NaOH -> RNH2 + Na2CO3 + 2NaBr + 2H2O}$. The product has <b>one carbon less</b> than the amide, because the carbonyl carbon is expelled as carbonate. In the mechanism, bromine first replaces one amide hydrogen to give an N-bromoamide; base removes the remaining N–H hydrogen and bromide is lost to form an <b>acyl nitrene</b>, $\ce{RCON:}$. This rearranges with migration of the alkyl group from carbon to nitrogen to give an isocyanate, $\ce{R-N=C=O}$, which is hydrolysed by alkali to the amine and carbonate. For example, propanamide gives ethanamine, $\ce{CH3CH2CONH2 -> CH3CH2NH2}$."},
                {"t": "p", "h": r"<b>Reduction of nitriles and amides.</b> Nitriles are reduced to primary amines with lithium aluminium hydride or with sodium in ethanol: $\ce{RCN + 4[H] -> RCH2NH2}$. Since the nitrile itself is made from an alkyl halide and KCN, the two-step sequence $\ce{RX -> RCN -> RCH2NH2}$ converts a halide into an amine with <b>one extra carbon</b>. Amides are reduced to amines by $\ce{LiAlH4}$, which removes the carbonyl oxygen: $\ce{RCONH2 + 4[H] -> RCH2NH2 + H2O}$. Catalytic hydrogenation of nitriles over Raney nickel is also used industrially."},
                {"t": "ex", "title": "Keeping track of the carbon chain", "q": r"Name the amine formed in each case and say whether the product has more, fewer or the same number of carbon atoms as the starting compound: (a) acetamide + $\ce{LiAlH4}$; (b) ethanenitrile reduced with $\ce{Na/C2H5OH}$; (c) bromoethane + KCN, then reduction of the product with $\ce{LiAlH4}$; (d) phthalimide + KOH, then bromoethane, then aqueous NaOH.", "steps": [
                    {"h": r"<b>(a) Reduction of an amide.</b> $\ce{CH3CONH2}$ has two carbons; $\ce{LiAlH4}$ reduces the carbonyl group to a methylene group, giving ethanamine, $\ce{CH3CH2NH2}$ — the same number of carbons."},
                    {"h": r"<b>(b) Reduction of a nitrile.</b> $\ce{CH3CN}$ has two carbons and is reduced to ethanamine, $\ce{CH3CH2NH2}$ — the same number of carbons as the nitrile, but one more than the methyl halide from which the nitrile would be made."},
                    {"h": r"<b>(c) Nitrile route from a halide.</b> Bromoethane plus KCN gives propanenitrile, $\ce{CH3CH2CN}$ (three carbons); reduction gives propan-1-amine, $\ce{CH3CH2CH2NH2}$. One carbon has been added."},
                    {"h": r"<b>(d) Gabriel synthesis.</b> Phthalimide is alkylated by bromoethane to give N-ethylphthalimide, which on hydrolysis gives ethanamine, $\ce{CH3CH2NH2}$ — the same two carbons as the halide."},
                ], "ans": r"(a) ethanamine, 2 C; (b) ethanamine, 2 C; (c) propan-1-amine, 3 C (one added); (d) ethanamine, 2 C. Only the nitrile route adds a carbon; Hofmann degradation is the one that removes one."},
                {"t": "tip", "title": "Exam tip: which route gives a pure primary amine?", "h": r"If the question says <b>pure primary aliphatic amine</b>, answer Gabriel phthalimide synthesis. If the starting material is an <b>amide</b> and the product has one carbon less, answer Hofmann bromamide degradation. If the question asks for the preparation of an <b>aromatic amine</b> from nitrobenzene, answer reduction with $\ce{Sn/HCl}$ (or $\ce{H2/Pd}$) followed by alkali."},
                {"t": "warn", "title": "Common slip", "h": r"Ammonolysis of an alkyl halide does <b>not</b> give only the primary amine — it gives a mixture, and excess ammonia only shifts the balance. And Gabriel synthesis fails for aryl halides, so it cannot make aniline; do not write it as an aromatic-amine preparation."},
            ],
        },
        {
            "id": "basicity-of-amines",
            "kicker": "9.3",
            "title": "How basic is an amine?",
            "blocks": [
                {"t": "p", "h": r"Amines are Brønsted bases because the lone pair on nitrogen accepts a proton, and Lewis bases because it donates a pair to an electron-deficient centre. In water, a base $\ce{B}$ sets up the equilibrium $\ce{B + H2O <=> BH+ + OH-}$, and the base strength is measured by the equilibrium constant $K_b$. A large $K_b$ means a strong base; because these numbers are small, chemists usually quote $\mathrm{p}K_b = -\log K_b$, so a <b>smaller pK<sub>b</sub> means a stronger base</b>."},
                {"t": "formula", "tex": r"K_b = \frac{[\ce{R3NH+}][\ce{OH-}]}{[\ce{R3N}]} \qquad \mathrm{p}K_b = -\log_{10} K_b", "note": r"Here $\ce{R3N}$ stands for any amine. For ammonia, $K_b = 1.8 \times 10^{-5}$ and $\mathrm{p}K_b = 4.75$ at 298 K. For aniline, $\mathrm{p}K_b = 9.42$ — about four orders of magnitude weaker as a base."},
                {"t": "p", "h": r"<b>Why amines are more basic than ammonia — with a catch.</b> An alkyl group releases electron density towards nitrogen by the <b>+I (inductive) effect</b>, increasing the electron density on nitrogen and making the lone pair more ready to accept a proton. In the <b>gas phase</b>, where there is no solvent to interfere, the order of basicity is therefore $\ce{(CH3)3N > (CH3)2NH > CH3NH2 > NH3}$ for the methylamines. In <b>aqueous solution</b> the order changes to $\ce{(CH3)2NH > CH3NH2 > (CH3)3N > NH3}$. Two extra effects are at work in water: the conjugate acid $\ce{BH+}$ is stabilised by hydrogen bonding with water (solvation), and bulky alkyl groups hinder that solvation and also make the approach of a proton harder. A tertiary amine’s conjugate acid has three alkyl groups around $\ce{NH+}$, which hinders hydrogen bonding with water; a tertiary amine therefore gains less from solvation and falls below the secondary amine."},
                {"t": "formula", "tex": r"\mathrm{p}K_a(\ce{R3NH+}) + \mathrm{p}K_b(\ce{R3N}) = 14.00 \qquad (\text{at } 298\ \text{K})", "note": r"A base and its conjugate acid are linked: a stronger base has a weaker conjugate acid. For example, the conjugate acid of methylamine has $\mathrm{p}K_a \approx 10.6$, while the conjugate acid of aniline has $\mathrm{p}K_a \approx 4.6$."},
                {"t": "fig", "cap": r"Basicity of selected amines in water, shown by pK<sub>b</sub> values (298 K). Smaller pK<sub>b</sub> means a stronger base. The methylamines are stronger bases than ammonia, while aniline and especially p-nitroaniline are much weaker because the lone pair is delocalised into the ring.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bar chart of pKb values comparing the basicity of amines">
  <text x="320" y="28" text-anchor="middle" class="lbl">pKb in water at 298 K (smaller pKb = stronger base)</text>
  <line x1="150" y1="46" x2="150" y2="270" class="line"/>
  <line x1="150" y1="270" x2="612" y2="270" class="line"/>
  <g class="thin" opacity="0.55">
    <line x1="216" y1="270" x2="216" y2="274"/><line x1="282" y1="270" x2="282" y2="274"/><line x1="348" y1="270" x2="348" y2="274"/><line x1="414" y1="270" x2="414" y2="274"/><line x1="480" y1="270" x2="480" y2="274"/><line x1="546" y1="270" x2="546" y2="274"/><line x1="612" y1="270" x2="612" y2="274"/>
  </g>
  <text x="150" y="288" text-anchor="middle" class="lbl-s">0</text>
  <text x="216" y="288" text-anchor="middle" class="lbl-s">2</text>
  <text x="282" y="288" text-anchor="middle" class="lbl-s">4</text>
  <text x="348" y="288" text-anchor="middle" class="lbl-s">6</text>
  <text x="414" y="288" text-anchor="middle" class="lbl-s">8</text>
  <text x="480" y="288" text-anchor="middle" class="lbl-s">10</text>
  <text x="546" y="288" text-anchor="middle" class="lbl-s">12</text>
  <text x="612" y="288" text-anchor="middle" class="lbl-s">14</text>
  <text x="140" y="64" text-anchor="end" class="lbl-s">(CH₃)₂NH</text>
  <rect x="150" y="52" width="108" height="18" rx="4" class="accfill"/>
  <text x="266" y="66" class="lbl-s">3.27</text>
  <text x="140" y="93" text-anchor="end" class="lbl-s">CH₃NH₂</text>
  <rect x="150" y="81" width="112" height="18" rx="4" class="accfill"/>
  <text x="270" y="95" class="lbl-s">3.38</text>
  <text x="140" y="122" text-anchor="end" class="lbl-s">(CH₃)₃N</text>
  <rect x="150" y="110" width="139" height="18" rx="4" class="accfill"/>
  <text x="297" y="124" class="lbl-s">4.22</text>
  <text x="140" y="151" text-anchor="end" class="lbl-s">NH₃</text>
  <rect x="150" y="139" width="157" height="18" rx="4" class="paper"/>
  <text x="315" y="153" class="lbl-s">4.75</text>
  <text x="140" y="180" text-anchor="end" class="lbl-s">p-toluidine</text>
  <rect x="150" y="168" width="294" height="18" rx="4" class="hi"/>
  <text x="452" y="182" class="lbl-s">8.92</text>
  <text x="140" y="209" text-anchor="end" class="lbl-s">aniline</text>
  <rect x="150" y="197" width="311" height="18" rx="4" class="hi"/>
  <text x="469" y="211" class="lbl-s">9.42</text>
  <text x="140" y="238" text-anchor="end" class="lbl-s">p-nitroaniline</text>
  <rect x="150" y="226" width="429" height="18" rx="4" class="hi"/>
  <text x="587" y="240" class="lbl-s">≈13.0</text>
  <rect x="150" y="308" width="16" height="12" rx="3" class="accfill"/>
  <text x="172" y="319" class="lbl-s">aliphatic amine</text>
  <rect x="292" y="308" width="16" height="12" rx="3" class="paper"/>
  <text x="314" y="319" class="lbl-s">ammonia</text>
  <rect x="396" y="308" width="16" height="12" rx="3" class="hi"/>
  <text x="418" y="319" class="lbl-s">aromatic amine</text>
</svg>'''},
                {"t": "p", "h": r"<b>Aniline is a much weaker base.</b> In aniline the lone pair on nitrogen is delocalised into the benzene ring by resonance: the $\ce{-NH2}$ group donates its lone pair towards the ortho and para positions, so the nitrogen carries a partial positive charge and the lone pair is simply not as available to take a proton. The phenyl group also withdraws electron density inductively because the ring carbon is sp² hybridised. Together these effects make aniline ($\mathrm{p}K_b = 9.42$) far weaker than ammonia ($\mathrm{p}K_b = 4.75$) and methylamine ($\mathrm{p}K_b = 3.38$)."},
                {"t": "table", "head": ["Substituent on aniline", "Electronic effect", "Effect on basicity", "Example"], "rows": [
                    [r"$\ce{-CH3}$", "Electron-releasing (+I, hyperconjugation)", "Increases basicity", "p-Toluidine > aniline"],
                    [r"$\ce{-OCH3}$", "Releases electrons by resonance (+R); −I is weaker", "Increases basicity", "p-Anisidine > p-toluidine"],
                    [r"$\ce{-Cl}$", "Withdraws by −I; weak +R does not cancel it", "Decreases basicity", "p-Chloroaniline < aniline"],
                    [r"$\ce{-NO2}$", "Strongly withdraws by both −R and −I", "Decreases basicity markedly", "p-Nitroaniline ≪ aniline"],
                ], "cap": "Electron-releasing groups push electron density towards nitrogen (or disperse the positive charge of the conjugate acid by stabilising the ring); electron-withdrawing groups do the opposite. The effect is strongest at the para position, where resonance operates."},
                {"t": "p", "h": r"<b>The two ways to measure basicity can disagree.</b> In the gas phase only the intrinsic electron-releasing effect of alkyl groups matters, so trimethylamine is the strongest of the methylamines. In water the solvation of the protonated amine and the steric crowding around nitrogen also matter, so dimethylamine is the strongest. In an exam, always note whether the comparison is in the gas phase or in aqueous solution."},
                {"t": "ex", "title": "Ranking bases in water", "q": r"Arrange the following in increasing order of basicity in aqueous solution, giving a reason for each step: aniline, p-nitroaniline, p-toluidine, ammonia, methylamine, dimethylamine.", "steps": [
                    {"h": r"<b>Separate the aromatic amines.</b> The lone pair of an aromatic amine is delocalised into the ring, so aromatic amines are far weaker bases than ammonia. Within the aromatic set, $\ce{-NO2}$ withdraws electrons and destabilises the conjugate acid, while $\ce{-CH3}$ releases electrons and stabilises it. Hence <b>p-nitroaniline &lt; aniline &lt; p-toluidine</b>."},
                    {"h": r"<b>Place ammonia.</b> Aniline and p-toluidine still have their lone pairs partly delocalised, so both are weaker than ammonia: p-nitroaniline ($\mathrm{p}K_b \approx 13.0$) &lt; aniline (9.42) &lt; p-toluidine (8.92) &lt; ammonia (4.75)."},
                    {"h": r"<b>Now the aliphatic amines.</b> Alkyl groups release electrons (+I), so methylamine ($\mathrm{p}K_b = 3.38$) and dimethylamine ($\mathrm{p}K_b = 3.27$) are stronger than ammonia. Dimethylamine beats methylamine in water because the second methyl group increases +I and the conjugate acid is still well solvated; trimethylamine would be weaker than both in water."},
                    {"h": r"<b>Collect the order.</b> Increasing basicity is: p-nitroaniline &lt; aniline &lt; p-toluidine &lt; ammonia &lt; methylamine &lt; dimethylamine."},
                ], "ans": r"p-Nitroaniline &lt; aniline &lt; p-toluidine &lt; $\ce{NH3}$ &lt; $\ce{CH3NH2}$ &lt; $\ce{(CH3)2NH}$."},
                {"t": "formula", "tex": r"[\ce{OH-}] = \sqrt{K_b\,c} \qquad \mathrm{pH} = 14 - \tfrac{1}{2}\left(\mathrm{p}K_b - \log c\right)", "note": r"For a weak base of concentration $c$ whose degree of ionisation is small. Example: $0.10\ \text{M}$ methylamine, $K_b = 4.4 \times 10^{-4}$: $[\ce{OH-}] = \sqrt{4.4 \times 10^{-4} \times 0.10} = 6.6 \times 10^{-3}\ \text{M}$, so $\mathrm{pOH} = 2.18$ and $\mathrm{pH} = 11.82$."},
                {"t": "warn", "title": "Common slip", "h": r"More alkyl groups do <b>not</b> always mean a stronger base in water: trimethylamine is weaker than dimethylamine in aqueous solution. And basicity order in the gas phase ($\ce{Me3N > Me2NH > MeNH2}$) is the reverse of the solution order at the top; do not mix the two."},
                {"t": "check", "q": r"Which of the following is the strongest base in aqueous solution?", "opts": ["Aniline", "p-Nitroaniline", "p-Toluidine", "Ammonia"], "ans": 2, "why": r"p-Toluidine is an aromatic amine, so it is weaker than ammonia, but among the aromatic amines the methyl group releases electrons and raises basicity relative to aniline. p-Nitroaniline, with a strongly withdrawing nitro group, is the weakest of all."},
            ],
        },
        {
            "id": "reactions-of-amines",
            "kicker": "9.4",
            "title": "Reactions of amines: acylation, tests and substitution",
            "blocks": [
                {"t": "p", "h": r"<b>Acylation and benzoylation.</b> The lone pair on nitrogen attacks an acid chloride or acid anhydride to form an amide: $\ce{C6H5NH2 + CH3COCl -> C6H5NHCOCH3 + HCl}$. The product, acetanilide (N-phenylacetamide), is far less basic than aniline because the nitrogen lone pair is now delocalised into the carbonyl group. For this reason acylation is used as a <b>protection</b> step: it masks the basic, activating $\ce{-NH2}$ group while a reaction is carried out on the ring, and the amine is released afterwards by hydrolysis with dilute acid or alkali. Aniline also reacts with benzoyl chloride in the presence of NaOH (Schotten–Baumann conditions) to give benzanilide, $\ce{C6H5NHCOC6H5}$."},
                {"t": "p", "h": r"<b>Carbylamine test for primary amines.</b> When a primary amine is warmed with chloroform and alcoholic potassium hydroxide, it gives an <b>isocyanide</b> with a foul, penetrating smell: $\ce{RNH2 + CHCl3 + 3KOH -> RNC + 3KCl + 3H2O}$. Aniline gives phenyl isocyanide, $\ce{C6H5NC}$. Secondary and tertiary amines do not give this reaction because they lack the two hydrogen atoms on nitrogen that the mechanism requires. The test is therefore specific for <b>primary amines</b>."},
                {"t": "fig", "cap": r"The Hinsberg test. Benzenesulphonyl chloride reacts with primary and secondary amines but not with tertiary amines. Only the N-alkylbenzenesulphonamide from a primary amine still has an N–H hydrogen, so only it dissolves in aqueous KOH; this separates a primary amine from a secondary one.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Flowchart of the Hinsberg test for primary, secondary and tertiary amines">
  <defs>
    <marker id="c09-hins" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="currentColor"/>
    </marker>
  </defs>
  <rect x="170" y="14" width="300" height="48" rx="14" class="accfill"/>
  <text x="320" y="34" text-anchor="middle" class="lbl">Amine + C₆H₅SO₂Cl (benzenesulphonyl chloride)</text>
  <text x="320" y="52" text-anchor="middle" class="lbl-s">shake, then add aqueous KOH</text>
  <line x1="170" y1="52" x2="76" y2="104" class="line" marker-end="url(#c09-hins)"/>
  <line x1="320" y1="62" x2="320" y2="104" class="line" marker-end="url(#c09-hins)"/>
  <line x1="470" y1="52" x2="566" y2="104" class="line" marker-end="url(#c09-hins)"/>
  <rect x="10" y="106" width="190" height="164" rx="14" class="paper"/>
  <rect x="226" y="106" width="190" height="164" rx="14" class="paper"/>
  <rect x="442" y="106" width="190" height="164" rx="14" class="paper"/>
  <rect x="10" y="106" width="190" height="36" rx="14" class="accfill"/>
  <rect x="226" y="106" width="190" height="36" rx="14" class="accfill"/>
  <rect x="442" y="106" width="190" height="36" rx="14" class="accfill"/>
  <text x="105" y="130" text-anchor="middle" class="lbl">1° amine (RNH₂)</text>
  <text x="321" y="130" text-anchor="middle" class="lbl">2° amine (R₂NH)</text>
  <text x="537" y="130" text-anchor="middle" class="lbl">3° amine (R₃N)</text>
  <text x="105" y="168" text-anchor="middle" class="math">RNH–SO₂C₆H₅</text>
  <text x="321" y="168" text-anchor="middle" class="math">R₂N–SO₂C₆H₅</text>
  <text x="537" y="168" text-anchor="middle" class="lbl">no reaction</text>
  <text x="105" y="192" text-anchor="middle" class="lbl-s">one N–H remains</text>
  <text x="321" y="192" text-anchor="middle" class="lbl-s">no N–H remains</text>
  <text x="537" y="192" text-anchor="middle" class="lbl-s">no N–H to replace</text>
  <text x="105" y="224" text-anchor="middle" class="lbl" style="fill:var(--accent)">soluble in KOH</text>
  <text x="321" y="224" text-anchor="middle" class="lbl">insoluble in KOH</text>
  <text x="537" y="224" text-anchor="middle" class="lbl">remains as 3° amine</text>
  <text x="105" y="248" text-anchor="middle" class="note">acidify: solid returns</text>
  <text x="321" y="248" text-anchor="middle" class="note">sulphonamide separates</text>
  <text x="537" y="248" text-anchor="middle" class="note">no sulphonamide formed</text>
  <text x="320" y="300" text-anchor="middle" class="lbl">Only a 1° amine gives a sulphonamide that dissolves in alkali</text>
  <text x="320" y="322" text-anchor="middle" class="note">the N–H of RNH–SO₂C₆H₅ is acidic and forms a potassium salt</text>
</svg>'''},
                {"t": "p", "h": r"<b>Hinsberg test.</b> Benzenesulphonyl chloride, $\ce{C6H5SO2Cl}$, is shaken with the amine and the mixture is then treated with aqueous KOH. A primary amine forms N-alkylbenzenesulphonamide, $\ce{C6H5SO2NHR}$, which still has an N–H hydrogen; that hydrogen is acidic, so the amide dissolves in KOH as its potassium salt. A secondary amine forms N,N-dialkylbenzenesulphonamide, $\ce{C6H5SO2NR2}$, with no N–H hydrogen, so it is insoluble in KOH. A tertiary amine has no N–H bond to replace and does not react at all; it remains as the free amine, insoluble in alkali. Acidifying the alkaline solution reprecipitates the primary sulphonamide."},
                {"t": "p", "h": r"<b>Reaction with nitrous acid.</b> Nitrous acid, $\ce{HNO2}$, is generated in situ from sodium nitrite and hydrochloric acid at low temperature. Its behaviour separates the classes of amine sharply. Primary aliphatic amines give an unstable diazonium ion that immediately loses nitrogen to give an alcohol, with brisk evolution of $\ce{N2}$ gas: $\ce{C2H5NH2 + HNO2 -> C2H5OH + N2 + H2O}$. Secondary amines give a yellow oily N-nitrosamine: $\ce{(C2H5)2NH + HNO2 -> (C2H5)2N-NO + H2O}$. Tertiary aliphatic amines do not give a useful reaction under these conditions. Aromatic primary amines, however, give a <b>stable diazonium salt</b> at 273–278 K, which is the starting point for Section 9.5."},
                {"t": "table", "head": ["Amine", "Product with $\\ce{HNO2}$", "Observation"], "rows": [
                    ["Primary aliphatic, $\\ce{RNH2}$", "Alcohol $\\ce{ROH}$ (via unstable diazonium ion)", "Brisk effervescence of $\\ce{N2}$ gas"],
                    ["Secondary aliphatic, $\\ce{R2NH}$", "N-Nitrosamine, $\\ce{R2N-NO}$", "Yellow oily liquid"],
                    ["Tertiary aliphatic, $\\ce{R3N}$", "No distinct reaction (forms a nitrite salt)", "No gas; no yellow oil"],
                    ["Primary aromatic, $\\ce{C6H5NH2}$", "Benzenediazonium chloride, $\\ce{C6H5N2+Cl-}$", "Clear solution at 273–278 K; stable only in cold"],
                ], "cap": "The difference between aliphatic and aromatic primary amines is stability: the aryl diazonium ion is stabilised by resonance with the ring, while the alkyl diazonium ion decomposes at once."},
                {"t": "ex", "title": "Working out three isomers from two tests", "q": r"Three compounds X, Y and Z all have molecular formula $\ce{C3H9N}$. X gives the carbylamine test. Y does not give the carbylamine test, but reacts with benzenesulphonyl chloride to give a product insoluble in KOH. Z gives neither the carbylamine test nor a Hinsberg sulphonamide. Identify the class of each compound and give a structural formula for each.", "steps": [
                    {"h": r"<b>Carbylamine test is for primary amines.</b> X is therefore a primary amine. The two primary amines of formula $\ce{C3H9N}$ are propan-1-amine, $\ce{CH3CH2CH2NH2}$, and propan-2-amine, $\ce{CH3CH(NH2)CH3}$; either is consistent with X’s reactions."},
                    {"h": r"<b>Hinsberg product insoluble in KOH means a secondary amine.</b> Y does not give the carbylamine test (not primary) but does react with $\ce{C6H5SO2Cl}$ (so it has an N–H). The secondary amine is N-methylethanamine, $\ce{CH3NHCH2CH3}$."},
                    {"h": r"<b>No reaction with benzenesulphonyl chloride means a tertiary amine.</b> Z has no N–H bond, so the third compound is N,N-dimethylmethanamine (trimethylamine), $\ce{(CH3)3N}$."},
                ], "ans": r"X is a primary amine (propan-1-amine or propan-2-amine); Y is the secondary amine N-methylethanamine; Z is the tertiary amine N,N-dimethylmethanamine."},
                {"t": "p", "h": r"<b>Electrophilic substitution of aniline.</b> The $\ce{-NH2}$ group is strongly activating and ortho/para-directing, but it also makes aniline very reactive and susceptible to oxidation. With <b>bromine water</b> at room temperature, aniline gives 2,4,6-tribromoaniline as a white precipitate immediately, without a catalyst: $\ce{C6H5NH2 + 3Br2 -> C6H2Br3NH2 + 3HBr}$. To get a single isomer, the amino group is protected by acetylation: aniline is converted to acetanilide, brominated in glacial acetic acid to give mainly p-bromoacetanilide, and then hydrolysed back to p-bromoaniline."},
                {"t": "p", "h": r"<b>Nitration needs protection.</b> In concentrated $\ce{HNO3}$ and concentrated $\ce{H2SO4}$, aniline is protonated to the anilinium ion, $\ce{C6H5NH3+}$. The positively charged $\ce{-NH3+}$ group is strongly deactivating and meta-directing, so the mixture contains a large amount of m-nitroaniline besides p-nitroaniline (and a little ortho). To obtain p-nitroaniline as the main product, aniline is acetylated to acetanilide, nitrated with a mixture of concentrated nitric and sulphuric acids, and the product hydrolysed with alkali or dilute acid. <b>Sulphonation</b> is gentler: aniline with concentrated $\ce{H2SO4}$ first forms anilinium hydrogen sulphate, which on heating to 453–473 K gives sulphanilic acid, p-aminobenzenesulphonic acid, $\ce{H2N-C6H4-SO3H}$; it exists as a zwitterion, $\ce{H3N+-C6H4-SO3-}$."},
                {"t": "recall", "q": r"Why does direct nitration of aniline with concentrated $\ce{HNO3}$ and $\ce{H2SO4}$ give a large amount of m-nitroaniline? How can p-nitroaniline be obtained instead?", "a": r"In the strongly acidic mixture aniline is protonated to the anilinium ion, $\ce{C6H5NH3+}$. The positive charge makes the ring strongly deactivated and the $\ce{-NH3+}$ group becomes meta-directing, so a large amount of the meta product forms. To get p-nitroaniline, protect the amino group by acetylation (acetanilide), nitrate the ring, then hydrolyse the acetyl group."},
                {"t": "warn", "title": "Common slip", "h": r"The carbylamine test needs a <b>primary</b> amine only. Aniline gives it; N-methylaniline and N,N-dimethylaniline do not. In the Hinsberg test, it is the <b>primary</b> amine’s sulphonamide that dissolves in KOH, not the secondary one. And aniline does not give a silver mirror unless it has been diazotised and converted — do not confuse it with an aldehyde."},
                {"t": "check", "q": r"Which amine gives a sulphonamide that dissolves in aqueous KOH in the Hinsberg test?", "opts": ["Trimethylamine", "Propan-2-amine", "N-Methylethanamine", "N,N-Dimethylaniline"], "ans": 1, "why": r"Propan-2-amine is a primary amine. Its product with benzenesulphonyl chloride is N-isopropylbenzenesulphonamide, which has one N–H hydrogen that is acidic and dissolves in KOH as the potassium salt. The secondary amine gives an insoluble sulphonamide, and tertiary amines do not react."},
            ],
        },
        {
            "id": "diazonium-salts",
            "kicker": "9.5",
            "title": "Diazonium salts: a nitrogen atom you can swap",
            "blocks": [
                {"t": "p", "h": r"<b>Preparation.</b> Aniline is diazotised by dissolving it in concentrated hydrochloric acid, cooling the solution to 273–278 K in an ice bath, and adding a cold solution of sodium nitrite slowly with stirring: $\ce{C6H5NH2 + NaNO2 + 2HCl -> C6H5N2+Cl- + NaCl + 2H2O}$. The diazonium ion, $\ce{C6H5N2+}$, is resonance-stabilised by the benzene ring, but the chloride salt is stable only in cold aqueous solution. On warming it decomposes to phenol and nitrogen, which is why diazotisation and all subsequent reactions are carried out in an ice bath."},
                {"t": "fig", "cap": r"Diazonium salts as a synthetic hub. The diazonium group can be replaced by chlorine, bromine, fluorine, iodine, hydroxyl, hydrogen or a nitrile group under different conditions, or retained in an azo coupling with phenol or aniline to give a dye.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Reaction map of benzenediazonium chloride conversions">
  <defs>
    <marker id="c09-dia" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="230" y="12" width="180" height="44" rx="14" class="paper"/>
  <text x="320" y="31" text-anchor="middle" class="lbl">Aniline + NaNO₂ + HCl</text>
  <text x="320" y="48" text-anchor="middle" class="lbl-s">273–278 K</text>
  <line x1="320" y1="56" x2="320" y2="142" class="acc" marker-end="url(#c09-dia)"/>
  <text x="330" y="96" class="lbl-s" style="fill:var(--accent)">diazotisation</text>
  <rect x="228" y="146" width="184" height="66" rx="16" class="accfill"/>
  <text x="320" y="176" text-anchor="middle" class="math">C₆H₅N₂⁺Cl⁻</text>
  <text x="320" y="198" text-anchor="middle" class="lbl-s">benzenediazonium chloride</text>
  <rect x="8" y="36" width="204" height="46" rx="12" class="paper"/>
  <text x="110" y="55" text-anchor="middle" class="lbl-s">Cu / HCl (Gattermann)</text>
  <text x="110" y="73" text-anchor="middle" class="lbl">chlorobenzene</text>
  <rect x="8" y="100" width="204" height="46" rx="12" class="paper"/>
  <text x="110" y="119" text-anchor="middle" class="lbl-s">H₃PO₂</text>
  <text x="110" y="137" text-anchor="middle" class="lbl">benzene</text>
  <rect x="8" y="164" width="204" height="46" rx="12" class="paper"/>
  <text x="110" y="183" text-anchor="middle" class="lbl-s">warm H₂O</text>
  <text x="110" y="201" text-anchor="middle" class="lbl">phenol</text>
  <rect x="8" y="228" width="204" height="46" rx="12" class="paper"/>
  <text x="110" y="247" text-anchor="middle" class="lbl-s">KI</text>
  <text x="110" y="265" text-anchor="middle" class="lbl">iodobenzene</text>
  <rect x="428" y="36" width="204" height="46" rx="12" class="paper"/>
  <text x="530" y="55" text-anchor="middle" class="lbl-s">Cu₂Cl₂ / HCl (Sandmeyer)</text>
  <text x="530" y="73" text-anchor="middle" class="lbl">chlorobenzene</text>
  <rect x="428" y="100" width="204" height="46" rx="12" class="paper"/>
  <text x="530" y="119" text-anchor="middle" class="lbl-s">CuCN / KCN (Sandmeyer)</text>
  <text x="530" y="137" text-anchor="middle" class="lbl">benzonitrile</text>
  <rect x="428" y="164" width="204" height="46" rx="12" class="paper"/>
  <text x="530" y="183" text-anchor="middle" class="lbl-s">HBF₄, then heat</text>
  <text x="530" y="201" text-anchor="middle" class="lbl">fluorobenzene</text>
  <rect x="428" y="228" width="204" height="46" rx="12" class="paper"/>
  <text x="530" y="247" text-anchor="middle" class="lbl-s">phenol, pH 9–10</text>
  <text x="530" y="265" text-anchor="middle" class="lbl">p-hydroxyazobenzene</text>
  <line x1="228" y1="166" x2="214" y2="62" class="acc" marker-end="url(#c09-dia)"/>
  <line x1="228" y1="172" x2="214" y2="124" class="acc" marker-end="url(#c09-dia)"/>
  <line x1="228" y1="180" x2="214" y2="186" class="acc" marker-end="url(#c09-dia)"/>
  <line x1="228" y1="190" x2="214" y2="248" class="acc" marker-end="url(#c09-dia)"/>
  <line x1="412" y1="166" x2="426" y2="62" class="acc" marker-end="url(#c09-dia)"/>
  <line x1="412" y1="172" x2="426" y2="124" class="acc" marker-end="url(#c09-dia)"/>
  <line x1="412" y1="180" x2="426" y2="186" class="acc" marker-end="url(#c09-dia)"/>
  <line x1="412" y1="190" x2="426" y2="248" class="acc" marker-end="url(#c09-dia)"/>
  <text x="320" y="318" text-anchor="middle" class="note">The bottom-right box is coupling: the –N=N– link stays in the dye.</text>
</svg>'''},
                {"t": "steps", "items": [
                    {"h": r"<b>Sandmeyer reactions.</b> Treating the diazonium chloride with freshly prepared copper(I) chloride in hydrochloric acid replaces $\ce{N2+}$ by chlorine: $\ce{C6H5N2Cl -> C6H5Cl + N2}$. Copper(I) bromide and hydrobromic acid give bromobenzene, and copper(I) cyanide with potassium cyanide gives benzonitrile: $\ce{C6H5N2Cl + KCN -> C6H5CN + N2 + KCl}$."},
                    {"h": r"<b>Gattermann reaction.</b> The same replacement of the diazonium group by chlorine (or bromine) is achieved with copper powder and hydrochloric acid (or hydrobromic acid) instead of a copper(I) halide: $\ce{C6H5N2Cl -> C6H5Cl + N2}$."},
                    {"h": r"<b>Balz–Schiemann reaction.</b> Fluorine cannot be introduced by a Sandmeyer route. The diazonium chloride is treated with fluoroboric acid, $\ce{HBF4}$, to precipitate diazonium tetrafluoroborate, which is dried and heated; it decomposes to fluorobenzene, nitrogen and boron trifluoride: $\ce{C6H5N2Cl + HBF4 -> C6H5F + N2 + BF3 + HCl}$."},
                    {"h": r"<b>Replacement by hydroxyl.</b> Warming the aqueous diazonium solution decomposes it to phenol with evolution of nitrogen: $\ce{C6H5N2Cl + H2O -> C6H5OH + N2 + HCl}$."},
                    {"h": r"<b>Replacement by hydrogen and by iodine.</b> Hypophosphorous acid, $\ce{H3PO2}$, reduces the diazonium group to hydrogen, giving benzene: $\ce{C6H5N2Cl + H3PO2 + H2O -> C6H6 + N2 + H3PO3 + HCl}$. Potassium iodide solution gives iodobenzene: $\ce{C6H5N2Cl + KI -> C6H5I + N2 + KCl}$."},
                ]},
                {"t": "p", "h": r"<b>Coupling reactions: making azo dyes.</b> Unlike the replacement reactions, coupling keeps both nitrogen atoms. In mildly alkaline solution (pH 9–10) the diazonium ion is attacked by the phenol ring at the position para to the hydroxyl group, giving an <b>azo compound</b>: $\ce{C6H5N2+Cl- + C6H5OH + NaOH -> C6H5-N=N-C6H4OH + NaCl + H2O}$. The product is p-hydroxyazobenzene, an orange dye. In mildly acidic or neutral solution, aniline couples in the same way to give p-aminoazobenzene, a yellow dye: $\ce{C6H5N2+Cl- + C6H5NH2 -> C6H5-N=N-C6H4NH2 + HCl}$. The medium matters: phenol must be partly converted to the more reactive phenoxide ion, so a mild alkali is used; too strong an alkali decomposes the diazonium salt, while strong acid suppresses phenoxide formation. Coupling occurs preferentially at the para position; if para is blocked, it takes place at ortho."},
                {"t": "p", "h": r"<b>Uses of diazonium salts.</b> Because the diazonium group can be replaced by so many different atoms, diazonium salts are the standard detour for making compounds that cannot be made directly from benzene — fluorobenzene, iodobenzene and substituted phenols are the classic examples. Their second great use is in <b>azo dyes</b>: coupling with phenols and aromatic amines produces a huge range of coloured compounds used to dye textiles, and some diazonium salts are used in dyeing and in the preparation of photographic and medicinal compounds."},
                {"t": "key", "title": "Why cold water and which medium?", "h": r"Keep diazonium salts <b>below 278 K</b> because they decompose on warming to a phenol and nitrogen. In coupling, <b>phenol needs mild alkali (pH 9–10)</b> so that some phenoxide ion, a much better nucleophile, is present; <b>aniline needs mildly acidic or neutral conditions</b> so that it is not fully protonated to the unreactive anilinium ion."},
                {"t": "warn", "title": "Common slip", "h": r"Sandmeyer and Gattermann reactions give chlorobenzene or bromobenzene; they do <b>not</b> give fluorobenzene. Fluorobenzene comes only from the Balz–Schiemann route via diazonium tetrafluoroborate. Also, coupling is <em>not</em> a method of replacing the diazonium group: the $\ce{-N=N-}$ link remains in the product."},
                {"t": "recall", "q": r"Starting from aniline, how would you prepare p-hydroxyazobenzene? Name the type of reaction involved in each step and state the condition used for the final step.", "a": r"Step 1: diazotisation of aniline with $\ce{NaNO2}$ and concentrated HCl at 273–278 K gives benzenediazonium chloride. Step 2: coupling with phenol at pH 9–10 (mildly alkaline) gives p-hydroxyazobenzene, an orange azo dye, with the azo link $\ce{-N=N-}$ joining the two rings at the position para to the hydroxyl group."},
            ],
        },
    ],
    "recap": [
        {"term": "Classification", "text": r"1° $\ce{RNH2}$, 2° $\ce{R2NH}$, 3° $\ce{R3N}$, quaternary $\ce{R4N+X-}$. 1° and 2° amines hydrogen-bond ($\ce{N-H...N}$); 3° amines do not, so they boil lowest."},
        {"term": "Preparation", "text": r"Nitrobenzene → aniline ($\ce{Sn/HCl}$); ammonolysis gives a mixture unless $\ce{NH3}$ is in excess; Gabriel gives pure 1° aliphatic amines only; Hofmann bromamide loses one carbon; nitrile reduction adds one carbon."},
        {"term": "Basicity", "text": r"Aqueous order: $\ce{(CH3)2NH > CH3NH2 > (CH3)3N > NH3 > C6H5NH2}$. Electron-releasing groups raise aniline’s basicity; $\ce{-NO2}$ lowers it sharply by −R and −I."},
        {"term": "Tests", "text": r"Carbylamine test: only 1° amines give a foul-smelling isocyanide with $\ce{CHCl3}$/alcoholic KOH. Hinsberg test: 1° sulphonamide dissolves in KOH; 2° sulphonamide does not; 3° amine does not react."},
        {"term": "Nitrous acid", "text": r"Aliphatic 1° → alcohol + $\ce{N2}$; 2° → yellow oily N-nitrosamine; 3° → no distinct reaction; aromatic 1° at 273–278 K → stable diazonium salt."},
        {"term": "Diazonium salts", "text": r"Sandmeyer ($\ce{Cu2Cl2/HCl}$, $\ce{Cu2Br2/HBr}$, $\ce{CuCN/KCN}$), Gattermann ($\ce{Cu/HCl}$), Balz–Schiemann ($\ce{HBF4}$, heat → $\ce{C6H5F}$), warm water → phenol, $\ce{H3PO2}$ → benzene, KI → iodobenzene, coupling with phenol (pH 9–10) → orange azo dye."},
    ],
    "bank": {
        "mcq": [
            {"q": "Which of the following gives the carbylamine test?", "opts": ["Diethylamine", "Trimethylamine", "Aniline", "N-Methylaniline"], "ans": 2, "why": r"The carbylamine test is given only by primary amines, which have two hydrogens on nitrogen. Aniline, $\ce{C6H5NH2}$, is a primary aromatic amine and gives phenyl isocyanide with $\ce{CHCl3}$ and alcoholic KOH. Diethylamine and N-methylaniline are secondary; trimethylamine is tertiary."},
            {"q": "The amine obtained when propanamide is treated with bromine and aqueous NaOH is:", "opts": ["Ethanamine", "Propan-1-amine", "Propan-2-amine", "N-Methylethanamine"], "ans": 0, "why": r"This is Hofmann bromamide degradation, in which the amide loses its carbonyl carbon as carbonate. $\ce{CH3CH2CONH2 + Br2 + 4NaOH -> CH3CH2NH2 + Na2CO3 + 2NaBr + 2H2O}$, so the product is ethanamine, with one carbon less than propanamide."},
            {"q": "Aniline reacts with bromine water at room temperature to give mainly:", "opts": ["p-Bromoaniline", "2,4,6-Tribromoaniline", "o-Bromoaniline", "m-Bromoaniline"], "ans": 1, "why": r"The $\ce{-NH2}$ group strongly activates the ring towards electrophilic substitution at both ortho and para positions. With excess bromine water, all three positions are attacked and a white precipitate of 2,4,6-tribromoaniline forms without a catalyst."},
            {"q": r"Benzenediazonium chloride reacts with $\ce{HBF4}$ and the dry product is heated. The main organic product is:", "opts": ["Chlorobenzene", "Bromobenzene", "Fluorobenzene", "Iodobenzene"], "ans": 2, "why": r"This is the Balz–Schiemann reaction. Diazonium tetrafluoroborate decomposes on heating to fluorobenzene, nitrogen and boron trifluoride. Chlorobenzene and bromobenzene come from Sandmeyer/Gattermann reactions, and iodobenzene from KI."},
            {"q": "Reduction of acetamide with lithium aluminium hydride gives:", "opts": ["Ethanol", "Ethanenitrile", "Ethanoic acid", "Ethanamine"], "ans": 3, "why": r"$\ce{LiAlH4}$ reduces the carbonyl group of an amide to a methylene group: $\ce{CH3CONH2 + 4[H] -> CH3CH2NH2 + H2O}$. The product is the primary amine ethanamine. Ethanol would require reduction of a carboxylic acid or ester, not an amide."},
        ],
        "ar": [
            {"assertion": "Aniline is less basic than ethylamine.", "reason": "The nitrogen atom of aniline is sp³ hybridised, which makes its lone pair less available for protonation.", "ans": 2, "why": r"The assertion is true, but the reason is false. Aniline is less basic because its lone pair is delocalised into the benzene ring by resonance (and the phenyl group withdraws electron density inductively). Hybridisation is not the explanation; the resonance delocalisation is."},
            {"assertion": "In aqueous solution, dimethylamine is a stronger base than trimethylamine.", "reason": "The conjugate acid of dimethylamine is better solvated by water, and trimethylamine’s bulky groups hinder solvation of its conjugate acid.", "ans": 0, "why": "Both statements are true and the reason explains the assertion. The +I effect favours trimethylamine, but in water the poorer solvation of $(\\ce{CH3})_3\\ce{NH+}$ and steric hindrance to protonation lower its basicity below that of dimethylamine."},
        ],
        "vsa": [
            {"q": "Why is the boiling point of ethanol higher than that of ethanamine, although both form hydrogen bonds?", "a": r"Oxygen is more electronegative than nitrogen, so an $\ce{O-H...O}$ hydrogen bond is stronger than an $\ce{N-H...N}$ hydrogen bond. Ethanol molecules are therefore held together more strongly and boil at about 351 K, while ethanamine boils near 290 K. The nitrogen atom in ethanamine is also less electronegative and the lone pair is more diffuse."},
            {"q": "How would you convert aniline into phenol? Give the reagents, conditions and the equation for the final step.", "a": r"Aniline is diazotised with cold $\ce{NaNO2}$ and concentrated HCl at 273–278 K to give benzenediazonium chloride, $\ce{C6H5N2+Cl-}$. The cold solution is then warmed with water: $\ce{C6H5N2Cl + H2O -> C6H5OH + N2 + HCl}$. The phenol is steam-distilled or extracted from the mixture."},
            {"q": "Give one chemical test to distinguish ethylamine from diethylamine.", "a": r"Use the <b>carbylamine test</b>: warm each amine with chloroform and alcoholic KOH. Ethylamine, a primary amine, gives ethyl isocyanide, $\ce{C2H5NC}$, with a foul smell; diethylamine, a secondary amine, does not give this reaction. (The Hinsberg test also distinguishes them: the product from ethylamine dissolves in KOH, while that from diethylamine is insoluble.)"},
        ],
        "sa": [
            {"q": "Describe the Hinsberg test to distinguish primary, secondary and tertiary amines. Write the equations involved.", "a": r"Each amine is shaken with benzenesulphonyl chloride, $\ce{C6H5SO2Cl}$, and then treated with aqueous KOH. A primary amine gives an N-alkylbenzenesulphonamide, $\ce{C6H5SO2NHR}$ ($\ce{C6H5SO2Cl + RNH2 -> C6H5SO2NHR + HCl}$). It has one N–H hydrogen, which is acidic, so the sulphonamide dissolves in KOH forming a potassium salt. A secondary amine gives N,N-dialkylbenzenesulphonamide, $\ce{C6H5SO2NR2}$ ($\ce{C6H5SO2Cl + R2NH -> C6H5SO2NR2 + HCl}$). It has no N–H hydrogen and is insoluble in KOH. A tertiary amine has no hydrogen on nitrogen to replace, so it does not react; it remains insoluble in alkali. Acidification of the alkaline solution from the primary amine reprecipitates the sulphonamide."},
            {"q": "Account for the following: (i) Direct nitration of aniline gives a large proportion of m-nitroaniline. (ii) How can p-nitroaniline be prepared from aniline? (iii) Why is aniline less basic than cyclohexylamine?", "a": r"(i) In concentrated $\ce{HNO3}$ and $\ce{H2SO4}$, aniline is protonated to the anilinium ion, $\ce{C6H5NH3+}$. The positive charge strongly deactivates the ring and the $\ce{-NH3+}$ group directs the incoming $\ce{NO2+}$ to the meta position, so a large amount of m-nitroaniline is formed. (ii) Aniline is first acetylated with acetic anhydride or acetyl chloride to acetanilide, which is nitrated with concentrated $\ce{HNO3/H2SO4}$ to give mainly p-nitroacetanilide; hydrolysis with dilute acid or alkali then gives p-nitroaniline. (iii) In aniline the nitrogen lone pair is delocalised into the benzene ring by resonance, so it is less available to accept a proton; in cyclohexylamine the lone pair is localised on nitrogen and the cyclohexyl group releases electrons (+I), making it a much stronger base."},
            {"q": "Starting from aniline, write equations for the preparation of (i) chlorobenzene, (ii) benzonitrile, (iii) benzene. Name the reactions.", "a": r"First convert aniline to benzenediazonium chloride: $\ce{C6H5NH2 + NaNO2 + 2HCl -> C6H5N2+Cl- + NaCl + 2H2O}$ at 273–278 K. (i) Sandmeyer reaction: $\ce{C6H5N2Cl -> C6H5Cl + N2}$ with $\ce{Cu2Cl2/HCl}$ (Sandmeyer); the Gattermann reaction with Cu/HCl also gives chlorobenzene. (ii) Sandmeyer reaction: $\ce{C6H5N2Cl + KCN -> C6H5CN + N2 + KCl}$ in the presence of $\ce{CuCN}$. (iii) Reduction with hypophosphorous acid: $\ce{C6H5N2Cl + H3PO2 + H2O -> C6H6 + N2 + H3PO3 + HCl}$."},
        ],
        "la": [
            {"q": r"(a) How is aniline converted into benzenediazonium chloride? Write the equation and state the temperature that must be maintained and why. (b) Write the chemical equations for the reactions of benzenediazonium chloride with (i) $\ce{CuCN/KCN}$ (ii) $\ce{H3PO2}$ (iii) $\ce{HBF4}$ followed by heating (iv) phenol in mildly alkaline solution. Name each reaction or process.", "a": r"(a) Aniline is dissolved in concentrated HCl and cooled to 273–278 K; a cold solution of $\ce{NaNO2}$ is added slowly with stirring: $\ce{C6H5NH2 + NaNO2 + 2HCl -> C6H5N2+Cl- + NaCl + 2H2O}$. The temperature must be kept below 278 K because diazonium chloride decomposes on heating to phenol and nitrogen; it is stable only in cold solution. (b) (i) Sandmeyer reaction with $\ce{CuCN/KCN}$: $\ce{C6H5N2Cl + KCN -> C6H5CN + N2 + KCl}$ (benzonitrile). (ii) Reduction by hypophosphorous acid: $\ce{C6H5N2Cl + H3PO2 + H2O -> C6H6 + N2 + H3PO3 + HCl}$ (benzene). (iii) Balz–Schiemann reaction: $\ce{C6H5N2Cl + HBF4 -> C6H5N2BF4}$; on heating, $\ce{C6H5N2BF4 -> C6H5F + N2 + BF3}$ (fluorobenzene). (iv) Azo coupling: $\ce{C6H5N2+Cl- + C6H5OH + NaOH -> C6H5-N=N-C6H4OH + NaCl + H2O}$ (p-hydroxyazobenzene, an orange azo dye)."},
            {"q": r"(a) Starting from nitrobenzene, describe two laboratory methods for preparing aniline. (b) Why is aniline a weaker base than ammonia? (c) How is aniline converted into p-bromoaniline in good yield? Why is protection of the amino group necessary?", "a": r"(a) Nitrobenzene is reduced by (i) tin (or iron) and concentrated hydrochloric acid: $\ce{C6H5NO2 + 6[H] -> C6H5NH2 + 2H2O}$; the anilinium chloride formed is treated with NaOH to liberate aniline. (ii) Catalytic hydrogenation over palladium or nickel: $\ce{C6H5NO2 + 3H2 -> C6H5NH2 + 2H2O}$ over palladium. (b) In aniline the lone pair on nitrogen is delocalised into the ring by resonance, reducing the electron density on nitrogen; the phenyl group also withdraws electron density inductively. In ammonia the lone pair is localised on nitrogen. Hence aniline ($\mathrm{p}K_b = 9.42$) is far weaker than ammonia ($\mathrm{p}K_b = 4.75$). (c) Aniline is acetylated with acetic anhydride or acetyl chloride to acetanilide, $\ce{C6H5NHCOCH3}$. Acetanilide is brominated with bromine in glacial acetic acid to give mainly p-bromoacetanilide, which is then hydrolysed with dilute acid or alkali to p-bromoaniline. Protection is necessary because free aniline with bromine water gives 2,4,6-tribromoaniline, and because the strongly activating, readily oxidised $\ce{-NH2}$ group would otherwise lead to multisubstitution and oxidation products."},
        ],
        "cb": [
            {"title": "From aniline to an azo dye", "intro": r"A primary aromatic amine A ($\ce{C6H7N}$) is treated with a cold mixture of sodium nitrite and concentrated hydrochloric acid at 273–278 K to give B. When B is warmed with water it gives C; with $\ce{CuCN/KCN}$ it gives D ($\ce{C7H5N}$); and with phenol at pH 9–10 it gives an orange compound E.", "parts": [
                {"q": "Identify A and B and write the equation for the formation of B. Why must the temperature be kept low?", "a": r"A is aniline, $\ce{C6H5NH2}$, and B is benzenediazonium chloride, $\ce{C6H5N2+Cl-}$. $\ce{C6H5NH2 + NaNO2 + 2HCl -> C6H5N2+Cl- + NaCl + 2H2O}$. The temperature is kept at 273–278 K because the diazonium salt decomposes on warming to phenol and nitrogen, evolving $\ce{N2}$ gas.", "m": 1},
                {"q": "Write the equations for the conversion of B into C and D, naming each reaction.", "a": r"$\ce{C6H5N2Cl + H2O -> C6H5OH + N2 + HCl}$ (warming with water; C is phenol). With $\ce{CuCN/KCN}$ (Sandmeyer reaction): $\ce{C6H5N2Cl + KCN -> C6H5CN + N2 + KCl}$; D is benzonitrile.", "m": 2},
                {"q": "Identify E and name the type of reaction. Why is the coupling carried out in mildly alkaline medium?", "a": r"E is p-hydroxyazobenzene, $\ce{C6H5-N=N-C6H4OH}$, formed by azo coupling: $\ce{C6H5N2+Cl- + C6H5OH + NaOH -> C6H5-N=N-C6H4OH + NaCl + H2O}$. The mild alkali converts some phenol into the phenoxide ion, which is a much more reactive nucleophile towards the diazonium ion; too strong an alkali decomposes the diazonium salt and strong acid suppresses phenoxide formation.", "m": 1},
            ]},
        ],
    },
}


from content.chapters.deep.c09 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
