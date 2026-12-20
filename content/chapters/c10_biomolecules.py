CHAPTER = {
    "slug": "biomolecules",
    "number": 10,
    "unit_label": "Unit X",
    "title": "Biomolecules",
    "marks": 5,
    "minutes": 14,
    "accent": "#2f8f3f",
    "tagline": "A single spoon of table sugar is two rings of carbon, oxygen and hydrogen locked together by one bond that your tongue recognises in an instant.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A DNA double helix with base-pair rungs">
  <circle cx="120" cy="122" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <g fill="none" stroke-linecap="round">
    <path d="M92 36 C 168 62, 168 94, 120 120 C 72 146, 72 178, 148 204" stroke="#fff" stroke-width="6"/>
    <path d="M148 36 C 72 62, 72 94, 120 120 C 168 146, 168 178, 92 204" stroke="#e6ff4d" stroke-width="6"/>
  </g>
  <g stroke="rgba(255,255,255,0.85)" stroke-width="4" stroke-linecap="round">
    <line x1="107" y1="56" x2="133" y2="56"/>
    <line x1="90" y1="78" x2="150" y2="78"/>
    <line x1="107" y1="98" x2="133" y2="98"/>
    <line x1="107" y1="144" x2="133" y2="144"/>
    <line x1="90" y1="164" x2="150" y2="164"/>
    <line x1="107" y1="184" x2="133" y2="184"/>
  </g>
  <circle cx="120" cy="120" r="7" fill="#e6ff4d"/>
  <path d="M196 34 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M36 64 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
  <circle cx="196" cy="196" r="5" fill="rgba(255,255,255,0.75)"/>
  <circle cx="40" cy="186" r="4" fill="rgba(255,255,255,0.6)"/>
</svg>''',
    "hook": [
        "Bite into a slice of bread and keep it in your mouth for half a minute. It begins to taste sweet — not because sugar was added, but because an enzyme in your saliva has been snapping the long starch chain into shorter pieces, all the way down to maltose. A few more minutes and the sweetness would deepen as maltase cuts maltose into two glucose units.",
        "Every meal you eat is a lesson in this chapter. Proteins are chains of amino acids joined by peptide bonds; enzymes are proteins folded so precisely that they pick out one molecule in a crowd; vitamins are coenzymes in waiting; and the instructions for building all of them are written in DNA, a double helix whose two strands are held together by hydrogen bonds between bases. Learn the few structures in this chapter and the biochemistry starts to look like ordinary organic chemistry.",
    ],
    "objectives": [
        "classify carbohydrates and describe the open-chain and cyclic structures of glucose and fructose",
        "distinguish reducing and non-reducing disaccharides and describe the linkages in starch, glycogen and cellulose",
        "explain the zwitterion structure of amino acids, peptide bond formation and the four levels of protein structure",
        "describe the action of enzymes and the classification, sources and deficiency diseases of vitamins",
        "distinguish DNA and RNA, describe the double helix and base pairing, and state the biological functions of nucleic acids",
    ],
    "sections": [
        {
            "id": "carbohydrates-glucose",
            "kicker": "10.1",
            "title": "Carbohydrates and the structure of glucose",
            "blocks": [
                {"t": "p", "h": r"<b>Carbohydrates</b> are optically active polyhydroxy aldehydes or ketones, or compounds that give such a substance on hydrolysis. Their old name, <em>hydrates of carbon</em>, comes from the general formula $\mathrm{C}_n(\mathrm{H}_2\mathrm{O})_n$: glucose is $\ce{C6H12O6}$ and sucrose is $\ce{C12H22O11}$. The formula is a useful guide, not a law — deoxyribose is $\ce{C5H10O4}$ and rhamnose is $\ce{C6H12O5}$ — so classification is based on structure and behaviour, not on the ratio of hydrogen to oxygen."},
                {"t": "formula", "tex": r"\mathrm{C}_n(\mathrm{H}_2\mathrm{O})_n", "note": r"Formal carbohydrate formula. Monosaccharides with an aldehyde group are <b>aldoses</b> (glucose, ribose); those with a ketone group are <b>ketoses</b> (fructose). A six-carbon aldose is an <b>aldohexose</b>; fructose is a <b>ketohexose</b>."},
                {"t": "table", "head": ["Class", "Examples", "Reducing nature", "What it means"], "rows": [
                    ["Monosaccharides", "Glucose, fructose, ribose", "All are reducing", "Single sugar unit; cannot be hydrolysed to a simpler sugar"],
                    ["Disaccharides", "Sucrose, maltose, lactose", "Sucrose non-reducing; maltose and lactose reducing", "Two monosaccharide units joined by a glycosidic bond"],
                    ["Oligosaccharides", "Raffinose (trisaccharide)", "Usually reducing", "Two to ten monosaccharide units"],
                    ["Polysaccharides", "Starch, glycogen, cellulose", "Non-reducing as such", "Large chains of many monosaccharide units; hydrolysis gives glucose"],
                ], "cap": "The size of the molecule decides the class; the presence or absence of a free aldehyde (or hemiacetal) group decides whether it is a reducing sugar."},
                {"t": "p", "h": r"<b>Glucose</b> is the most important monosaccharide. It is prepared in the laboratory by boiling sucrose with dilute sulphuric acid (hydrolysis gives glucose and fructose) and crystallising the glucose, or from starch by hydrolysis with dilute acid under pressure. Its open-chain structure, worked out from the reactions below, is a six-carbon chain with an aldehyde group at C1, four secondary hydroxyl groups on C2–C5, and a primary hydroxyl group at C6: $\ce{CH2OH(CHOH)4CHO}$. It is an <b>aldohexose</b> and is called <b>D-glucose</b> because the hydroxyl at the highest-numbered stereocentre (C5) lies on the right in the Fischer projection."},
                {"t": "fig", "cap": r"Open-chain D-glucose on the left (CHO at C1, four secondary OH groups, CH₂OH at C6) and its two cyclic forms on the right. In the pyranose ring, the anomeric carbon C1 carries the OH: down in the α-form (trans to the CH₂OH group) and up in the β-form (cis to it).", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Open-chain D-glucose and the alpha and beta pyranose rings">
  <defs>
    <marker id="c10-cyc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="var(--accent)"/>
    </marker>
  </defs>
  <line x1="88" y1="42" x2="88" y2="204" stroke="currentColor" stroke-width="2.4"/>
  <text x="88" y="36" text-anchor="middle" class="math">CHO</text>
  <text x="88" y="228" text-anchor="middle" class="math">CH₂OH</text>
  <circle cx="88" cy="66" r="4" fill="currentColor"/>
  <circle cx="88" cy="102" r="4" fill="currentColor"/>
  <circle cx="88" cy="138" r="4" fill="currentColor"/>
  <circle cx="88" cy="174" r="4" fill="currentColor"/>
  <text x="62" y="71" text-anchor="end" class="lbl-s">H</text>
  <text x="114" y="71" class="lbl-s">OH</text>
  <text x="62" y="107" text-anchor="end" class="lbl-s">HO</text>
  <text x="114" y="107" class="lbl-s">H</text>
  <text x="62" y="143" text-anchor="end" class="lbl-s">H</text>
  <text x="114" y="143" class="lbl-s">OH</text>
  <text x="62" y="179" text-anchor="end" class="lbl-s">H</text>
  <text x="114" y="179" class="lbl-s">OH</text>
  <text x="88" y="252" text-anchor="middle" class="lbl">open-chain D-glucose</text>
  <text x="88" y="270" text-anchor="middle" class="note">4 secondary OH, 1 primary OH</text>
  <path d="M176 150 C 196 132 214 132 232 146" class="acc" marker-end="url(#c10-cyc)"/>
  <text x="204" y="178" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">cyclises</text>
  <path d="M376 120 L353 160 L307 160 L284 120 L307 80 L353 80 Z" class="line"/>
  <circle cx="353" cy="80" r="11" class="accfill"/>
  <text x="353" y="85" text-anchor="middle" class="lbl-s">O</text>
  <line x1="307" y1="80" x2="307" y2="62" class="line"/>
  <text x="307" y="52" text-anchor="middle" class="lbl-s">CH₂OH</text>
  <line x1="376" y1="120" x2="388" y2="144" class="line"/>
  <text x="394" y="156" class="lbl-s">OH</text>
  <text x="330" y="226" text-anchor="middle" class="lbl">α-D-glucopyranose</text>
  <text x="330" y="244" text-anchor="middle" class="note">C1–OH down (trans to CH₂OH)</text>
  <path d="M586 120 L563 160 L517 160 L494 120 L517 80 L563 80 Z" class="line"/>
  <circle cx="563" cy="80" r="11" class="accfill"/>
  <text x="563" y="85" text-anchor="middle" class="lbl-s">O</text>
  <line x1="517" y1="80" x2="517" y2="62" class="line"/>
  <text x="517" y="52" text-anchor="middle" class="lbl-s">CH₂OH</text>
  <line x1="586" y1="120" x2="594" y2="98" class="line"/>
  <text x="600" y="90" class="lbl-s">OH</text>
  <text x="540" y="226" text-anchor="middle" class="lbl">β-D-glucopyranose</text>
  <text x="540" y="244" text-anchor="middle" class="note">C1–OH up (cis to CH₂OH)</text>
  <text x="320" y="304" text-anchor="middle" class="note">In water a trace (≈0.1%) of the open-chain form lets glucose reduce Tollens’ reagent.</text>
</svg>'''},
                {"t": "p", "h": r"<b>Evidence for the open-chain structure.</b> Each reaction below reveals one piece of the molecule. Prolonged heating with HI reduces all the hydroxyl groups and gives n-hexane, showing that the six carbons form an unbranched chain. Bromine water oxidises only the aldehyde group to a carboxyl group, giving <b>gluconic acid</b>: $\ce{CH2OH(CHOH)4CHO + Br2 + H2O -> CH2OH(CHOH)4COOH + 2HBr}$. Concentrated nitric acid oxidises both ends — the aldehyde and the terminal $\ce{CH2OH}$ — to give the dicarboxylic <b>saccharic acid</b>, $\ce{HOOC(CHOH)4COOH}$. With HCN, glucose adds a molecule of hydrogen cyanide across the carbonyl group to form a <b>cyanohydrin</b>, confirming the carbonyl group. Acetic anhydride converts all five hydroxyl groups into acetate esters, giving <b>glucose pentaacetate</b>, and phenylhydrazine gives a crystalline <b>osazone</b> (glucosazone). Glucose also reduces Tollens’ and Fehling’s solutions and forms an oxime with hydroxylamine."},
                {"t": "p", "h": r"<b>The cyclic structure.</b> In water, glucose does not behave like a simple aldehyde — it does not give a stable Schiff’s base, and its optical rotation drifts. The explanation is a ring: the hydroxyl at C5 attacks the aldehyde carbon at C1 to form a six-membered <b>hemiacetal</b> ring, called a pyranose ring after pyran. The new carbon at C1 is a stereocentre, the <b>anomeric carbon</b>. If its OH points down in the Haworth projection (trans to the $\ce{CH2OH}$ at C5) the form is <b>α-D-glucopyranose</b>, specific rotation $+111^\circ$; if the OH points up (cis to $\ce{CH2OH}$) it is <b>β-D-glucopyranose</b>, specific rotation $+19.2^\circ$. In water each form slowly equilibrates with the other through the open-chain aldehyde; the rotation settles at $+52.5^\circ$. This change of specific rotation with time is called <b>mutarotation</b>."},
                {"t": "key", "title": "Why glucose still tests as an aldehyde", "h": r"Only about <b>0.1%</b> of glucose molecules exist in the open-chain aldehyde form in aqueous solution at equilibrium. That trace is enough: as Tollens’ reagent or bromine water consumes the aldehyde, the cyclic forms open up to replace it, and the reaction goes to completion. The cyclic forms are the reservoir; the open-chain form is the reactive intermediate."},
                {"t": "ex", "title": "Reading structure from reactions", "q": r"D-Glucose gives a pentaacetate with acetic anhydride, a cyanohydrin with HCN, gluconic acid with bromine water, and saccharic acid with concentrated $\ce{HNO3}$. What does each observation establish about its structure?", "steps": [
                    {"h": r"<b>Pentaacetate:</b> five acetyl groups are introduced, so the open-chain molecule contains <b>five hydroxyl groups</b> — four on C2–C5 and one at C6."},
                    {"h": r"<b>Cyanohydrin:</b> HCN adds to a carbonyl group, so the molecule contains an <b>aldehyde or ketone</b> group. Since the compound reduces Tollens’ reagent, the group is an <b>aldehyde</b> at C1."},
                    {"h": r"<b>Gluconic acid:</b> bromine water — a mild oxidant — oxidises only the aldehyde to a carboxyl group. So the aldehyde is at one end and there is no other easily oxidised carbonyl group."},
                    {"h": r"<b>Saccharic acid:</b> concentrated $\ce{HNO3}$ oxidises both ends to carboxyl groups, so the other end must be a <b>primary alcohol, $\ce{CH2OH}$</b>. Together with the straight six-carbon chain (proved by conversion to n-hexane with HI), this gives $\ce{CH2OH(CHOH)4CHO}$."},
                ], "ans": r"D-Glucose is a straight-chain aldohexose, $\ce{CH2OH(CHOH)4CHO}$, with five hydroxyl groups, an aldehyde at C1 and a primary alcohol at C6."},
                {"t": "check", "q": r"How many secondary hydroxyl groups are present in the open-chain structure of D-glucose?", "opts": ["2", "3", "4", "5"], "ans": 2, "why": r"Open-chain glucose is $\ce{CH2OH(CHOH)4CHO}$. C1 is an aldehyde and C6 is a primary alcohol ($\ce{CH2OH}$); the remaining four carbons, C2–C5, each carry an $\ce{CH(OH)}$ group, so there are four secondary hydroxyl groups."},
            ],
        },
        {
            "id": "fructose-disaccharides-polysaccharides",
            "kicker": "10.2",
            "title": "Fructose, the disaccharides and the polysaccharides",
            "blocks": [
                {"t": "p", "h": r"<b>Fructose</b> is an isomer of glucose, $\ce{C6H12O6}$, but it is a <b>ketohexose</b>: its open-chain form has a ketone group at C2, $\ce{CH2OHCO(CHOH)3CH2OH}$. It is laevorotatory ($-92.4^\circ$) and is also called fruit sugar. Although it is a ketose, fructose reduces Tollens’ and Fehling’s reagents. In alkaline solution the α-hydroxy ketone group rearranges through an enediol intermediate into an aldose (glucose and mannose), which then gives the usual aldehyde tests. In sucrose, fructose is present as a five-membered <b>furanose</b> ring."},
                {"t": "p", "h": r"<b>Sucrose</b> is ordinary table sugar. It is made of an α-D-glucopyranose unit joined to a β-D-fructofuranose unit through a glycosidic bond between C1 of glucose and C2 of fructose: an <b>α-1,2-glycosidic linkage</b>. Both anomeric carbons are used up in the bond, so neither ring can open to an aldehyde — sucrose is a <b>non-reducing sugar</b>. Hydrolysis with dilute acid or with the enzyme invertase gives one molecule each of D-glucose and D-fructose. Sucrose is dextrorotatory ($+66.5^\circ$), but the equimolar product mixture is laevorotatory (about $-20^\circ$): the sign of rotation has been inverted, so the mixture is called <b>invert sugar</b>."},
                {"t": "table", "head": ["Disaccharide", "Units joined", "Glycosidic linkage", "Reducing?", "Enzyme that hydrolyses it"], "rows": [
                    ["Sucrose", "α-D-glucose + β-D-fructose", "α-1,2 (C1 of glucose to C2 of fructose)", "No", "Invertase (sucrase)"],
                    ["Maltose", "Two D-glucose units", "α-1,4 (C1 of one glucose to C4 of the next)", "Yes", "Maltase"],
                    ["Lactose", "β-D-galactose + D-glucose", "β-1,4 (C1 of galactose to C4 of glucose)", "Yes", "Lactase (β-galactosidase)"],
                ], "cap": "A disaccharide is reducing only if one of its anomeric carbons is still free as a hemiacetal. In sucrose both anomeric carbons are locked in the glycosidic bond, so it cannot reduce Tollens’ or Fehling’s reagent."},
                {"t": "fig", "cap": r"Maltose, the disaccharide obtained from starch. C1 of the left α-D-glucopyranose unit is joined to C4 of the right glucose unit through an oxygen atom (α-1,4-glycosidic bond). The right-hand ring still has a free anomeric carbon at C1, so maltose is a reducing sugar.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Maltose with two glucose rings joined by an alpha-1,4 glycosidic bond">
  <text x="320" y="36" text-anchor="middle" class="lbl-s">Two glucose units joined by loss of H₂O between C1–OH and C4–OH</text>
  <path d="M236 150 L208 198 L152 198 L124 150 L152 102 L208 102 Z" class="line"/>
  <path d="M496 150 L468 198 L412 198 L384 150 L412 102 L468 102 Z" class="line"/>
  <circle cx="208" cy="102" r="11" class="accfill"/>
  <text x="208" y="107" text-anchor="middle" class="lbl-s">O</text>
  <circle cx="468" cy="102" r="11" class="accfill"/>
  <text x="468" y="107" text-anchor="middle" class="lbl-s">O</text>
  <line x1="152" y1="102" x2="152" y2="84" class="line"/>
  <text x="152" y="74" text-anchor="middle" class="lbl-s">CH₂OH</text>
  <line x1="412" y1="102" x2="412" y2="84" class="line"/>
  <text x="412" y="74" text-anchor="middle" class="lbl-s">CH₂OH</text>
  <line x1="124" y1="150" x2="106" y2="150" class="line"/>
  <text x="100" y="155" text-anchor="end" class="lbl-s">HO</text>
  <line x1="496" y1="150" x2="514" y2="128" class="line"/>
  <text x="520" y="120" class="lbl-s">OH</text>
  <line x1="236" y1="150" x2="286" y2="150" class="line"/>
  <line x1="324" y1="150" x2="384" y2="150" class="line"/>
  <circle cx="305" cy="150" r="17" class="accfill"/>
  <text x="305" y="157" text-anchor="middle" class="big">O</text>
  <text x="305" y="122" text-anchor="middle" class="lbl" style="fill:var(--accent)">α-1,4-glycosidic bond</text>
  <text x="242" y="170" class="lbl-s">C1</text>
  <text x="378" y="170" text-anchor="end" class="lbl-s">C4</text>
  <text x="180" y="238" text-anchor="middle" class="lbl">α-D-glucopyranose unit</text>
  <text x="180" y="257" text-anchor="middle" class="note">anomeric C1 is locked in the bridge</text>
  <text x="500" y="238" text-anchor="middle" class="lbl">D-glucopyranose unit</text>
  <text x="500" y="257" text-anchor="middle" class="note">free anomeric C1 → reducing sugar</text>
  <text x="320" y="296" text-anchor="middle" class="lbl-s">In maltose, C1 of one glucose is joined to C4 of the next through an oxygen bridge.</text>
  <text x="320" y="318" text-anchor="middle" class="lbl-s">The right-hand ring keeps a free anomeric C1, so maltose reduces Tollens’ reagent.</text>
</svg>'''},
                {"t": "p", "h": r"<b>Polysaccharides.</b> <b>Starch</b> is the main storage carbohydrate of plants. It has two components: <b>amylose</b> (about 15–20%), a straight chain of α-D-glucopyranose units joined by α-1,4-glycosidic bonds, and <b>amylopectin</b> (about 80–85%), a branched chain with α-1,4 links along the chain and α-1,6 links at the branch points. Starch gives a blue-black colour with iodine. <b>Glycogen</b>, the animal storage polysaccharide, is stored in liver and muscle and is more highly branched than amylopectin; its branches are also α-1,4 and α-1,6 linked. <b>Cellulose</b> is the structural material of plant cell walls, cotton and wood: it is a straight-chain polymer of β-D-glucopyranose units joined by β-1,4-glycosidic bonds. Long parallel cellulose chains are held side by side by hydrogen bonds, giving tough fibres."},
                {"t": "p", "h": r"<b>Why we cannot digest cellulose.</b> Human digestive enzymes hydrolyse α-glycosidic linkages, such as the α-1,4 bonds of starch, but they cannot break the β-1,4 linkages of cellulose; we do not produce cellulase. Cellulose therefore passes through the gut as dietary fibre. Ruminants such as cows and buffaloes can digest it because their rumen contains bacteria that supply cellulase, breaking cellulose down to glucose. The β-linkage also makes cellulose fibres straight and rigid: each glucose unit is flipped relative to its neighbour, so the chains pack neatly and hold water, which is exactly what a plant cell wall needs."},
                {"t": "ex", "title": "Deduction from hydrolysis and optical rotation", "q": r"A disaccharide X is non-reducing. On hydrolysis with dilute acid it gives D-glucose and D-fructose in equimolar amounts, and the specific rotation of the solution changes from $+66.5^\circ$ to about $-20^\circ$. Identify X and its glycosidic linkage, and explain both observations.", "steps": [
                    {"h": r"<b>Identify the units.</b> The only common disaccharide that gives glucose and fructose is <b>sucrose</b>. Since hydrolysis gives two different monosaccharides, X is sucrose."},
                    {"h": r"<b>Explain the non-reducing behaviour.</b> In sucrose, C1 of α-D-glucose and C2 of β-D-fructose are joined through an α-1,2-glycosidic bond. Both anomeric carbons are involved, so neither ring has a free hemiacetal group that could open to an aldehyde."},
                    {"h": r"<b>Explain the rotation change.</b> Sucrose is dextrorotatory ($+66.5^\circ$). Hydrolysis gives equimolar glucose ($+52.5^\circ$) and fructose ($-92.4^\circ$); the average is strongly negative, about $-20^\circ$. The sign of the rotation is inverted, which is why the product is called invert sugar."},
                ], "ans": r"X is sucrose; the linkage is α-1,2 between C1 of α-D-glucose and C2 of β-D-fructose. Both anomeric carbons are locked, so sucrose is non-reducing; hydrolysis gives invert sugar, whose rotation is laevorotatory."},
                {"t": "recall", "q": r"Why is sucrose non-reducing while maltose is reducing, even though both are disaccharides?", "a": r"In sucrose the glycosidic bond joins the anomeric carbon C1 of glucose to the anomeric carbon C2 of fructose (α-1,2), so both anomeric carbons are locked and neither ring can open to an aldehyde. In maltose only C1 of the first glucose is used in the α-1,4 link; the second glucose keeps a free anomeric carbon (hemiacetal) at C1, which can open to an aldehyde and reduce Tollens’ or Fehling’s reagent."},
            ],
        },
        {
            "id": "amino-acids-and-proteins",
            "kicker": "10.3",
            "title": "Amino acids, peptides and proteins",
            "blocks": [
                {"t": "p", "h": r"<b>Amino acids</b> are the building blocks of proteins. An α-amino acid has an amino group and a carboxyl group on the same carbon: $\ce{R-CH(NH2)-COOH}$. Twenty different α-amino acids occur commonly in proteins, differing only in the side chain R. They are classified as <b>acidic</b> (two carboxyl groups, one amino group — aspartic acid, glutamic acid), <b>basic</b> (two amino groups, one carboxyl group — lysine, arginine, histidine) or <b>neutral</b> (one of each — glycine, alanine, valine, leucine, serine, cysteine, phenylalanine, tyrosine, tryptophan, methionine, proline and others). Glycine, $\ce{R = H}$, is the simplest and the only achiral one. <b>Essential amino acids</b> cannot be made by the body in adequate amounts and must come from food: valine, leucine, isoleucine, phenylalanine, methionine, threonine, tryptophan and lysine. The others — glycine, alanine, serine, cysteine, tyrosine, aspartic acid, glutamic acid and several more — are <b>non-essential</b>."},
                {"t": "p", "h": r"<b>Zwitterion and amphoteric nature.</b> In the solid state and in aqueous solution an amino acid is not present as the neutral molecule $\ce{H2N-CHR-COOH}$. The acidic carboxyl group transfers a proton to the basic amino group, giving a dipolar ion called a <b>zwitterion</b>: $\ce{H3N+-CHR-COO-}$. It has both a positive and a negative charge, so its net charge is zero. Because it has an acidic group and a basic group, an amino acid is <b>amphoteric</b>: in acidic solution it accepts a proton to become a cation, and in alkaline solution it loses a proton to become an anion. The pH at which the zwitterion has no net charge and does not move in an electric field is its <b>isoelectric point</b> (pI). Naturally occurring amino acids in proteins are mostly the L-isomers when their configuration is referred to D- and L-glyceraldehyde. The absolute R/S system can give the opposite label: L-cysteine has the R configuration because the $\ce{-CH2SH}$ side chain has higher priority than $\ce{-COOH}$."},
                {"t": "fig", "cap": r"An α-amino acid as a zwitterion and its behaviour with acid and base. At the isoelectric point the dipolar ion has no net charge; in acidic solution it is protonated to a cation, and in basic solution it is deprotonated to an anion.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Zwitterion of an amino acid and its forms in acidic and basic solution">
  <defs>
    <marker id="c10-zw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="var(--accent)"/>
    </marker>
  </defs>
  <text x="106" y="70" text-anchor="middle" class="lbl">acidic medium (low pH)</text>
  <text x="320" y="70" text-anchor="middle" class="lbl">isoelectric point</text>
  <text x="534" y="70" text-anchor="middle" class="lbl">basic medium (high pH)</text>
  <rect x="16" y="88" width="180" height="146" rx="16" class="paper"/>
  <rect x="230" y="88" width="180" height="146" rx="16" class="accfill"/>
  <rect x="444" y="88" width="180" height="146" rx="16" class="paper"/>
  <text x="106" y="116" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">net charge +1</text>
  <text x="320" y="116" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">net charge 0</text>
  <text x="534" y="116" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">net charge −1</text>
  <text x="48" y="168" text-anchor="middle" class="lbl">H₃N⁺</text>
  <text x="106" y="170" text-anchor="middle" class="big">CH</text>
  <text x="164" y="168" text-anchor="middle" class="lbl">COOH</text>
  <line x1="70" y1="160" x2="84" y2="160" class="line"/>
  <line x1="128" y1="160" x2="136" y2="160" class="line"/>
  <line x1="106" y1="178" x2="106" y2="196" class="line"/>
  <text x="106" y="214" text-anchor="middle" class="lbl">R</text>
  <text x="262" y="168" text-anchor="middle" class="lbl">H₃N⁺</text>
  <text x="320" y="170" text-anchor="middle" class="big">CH</text>
  <text x="378" y="168" text-anchor="middle" class="lbl">COO⁻</text>
  <line x1="284" y1="160" x2="298" y2="160" class="line"/>
  <line x1="342" y1="160" x2="350" y2="160" class="line"/>
  <line x1="320" y1="178" x2="320" y2="196" class="line"/>
  <text x="320" y="214" text-anchor="middle" class="lbl">R</text>
  <text x="476" y="168" text-anchor="middle" class="lbl">H₂N</text>
  <text x="534" y="170" text-anchor="middle" class="big">CH</text>
  <text x="592" y="168" text-anchor="middle" class="lbl">COO⁻</text>
  <line x1="498" y1="160" x2="512" y2="160" class="line"/>
  <line x1="556" y1="160" x2="564" y2="160" class="line"/>
  <line x1="534" y1="178" x2="534" y2="196" class="line"/>
  <text x="534" y="214" text-anchor="middle" class="lbl">R</text>
  <line x1="200" y1="160" x2="224" y2="160" class="acc" marker-end="url(#c10-zw)"/>
  <line x1="414" y1="160" x2="438" y2="160" class="acc" marker-end="url(#c10-zw)"/>
  <text x="211" y="146" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">−H⁺</text>
  <text x="425" y="146" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">−H⁺</text>
  <text x="320" y="270" text-anchor="middle" class="lbl-s">The zwitterion carries both a positive and a negative charge, so its net charge is zero.</text>
  <text x="320" y="292" text-anchor="middle" class="lbl-s">In acid it gains a proton; in base it loses one — this is why amino acids are amphoteric.</text>
  <text x="320" y="314" text-anchor="middle" class="note">At the isoelectric point the amino acid does not migrate in an electric field.</text>
</svg>'''},
                {"t": "p", "h": r"<b>Peptide bond.</b> When the carboxyl group of one amino acid reacts with the amino group of another, a molecule of water is lost and a $\ce{-CO-NH-}$ linkage — an amide bond called a <b>peptide bond</b> — is formed. Glycine + alanine gives the dipeptide glycylalanine, $\ce{H2N-CH2-CO-NH-CH(CH3)-COOH}$. By convention the free $\ce{-NH2}$ end is written on the left as the <b>N-terminal</b> end and the free $\ce{-COOH}$ end on the right as the <b>C-terminal</b> end. A chain of two amino acids is a dipeptide, three a tripeptide, and many a polypeptide; a polypeptide of more than about fifty amino acids, folded into a definite three-dimensional shape, is a protein."},
                {"t": "fig", "cap": r"Peptide bond formation. The –OH of glycine’s carboxyl group and the –H of alanine’s amino group leave as water, joining the two amino acids by a –CO–NH– bond to form the dipeptide glycylalanine.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Formation of a peptide bond between glycine and alanine">
  <defs>
    <marker id="c10-pep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 Z" fill="var(--accent)"/>
    </marker>
  </defs>
  <text x="320" y="32" text-anchor="middle" class="lbl">Formation of a dipeptide: glycylalanine</text>
  <rect x="20" y="58" width="204" height="70" rx="14" class="paper"/>
  <text x="122" y="82" text-anchor="middle" class="lbl">glycine</text>
  <text x="122" y="108" text-anchor="middle" class="math">H₂N–CH₂–COOH</text>
  <rect x="20" y="156" width="204" height="70" rx="14" class="paper"/>
  <text x="122" y="180" text-anchor="middle" class="lbl">alanine</text>
  <text x="122" y="206" text-anchor="middle" class="math">H₂N–CH(CH₃)–COOH</text>
  <line x1="228" y1="142" x2="294" y2="142" class="acc" marker-end="url(#c10-pep)"/>
  <text x="262" y="124" text-anchor="middle" class="lbl-s" style="fill:var(--accent)">− H₂O</text>
  <rect x="304" y="72" width="316" height="146" rx="16" class="paper"/>
  <text x="462" y="98" text-anchor="middle" class="lbl">glycylalanine (a dipeptide)</text>
  <text x="462" y="132" text-anchor="middle" class="math">H₂N–CH₂–CO–NH–CH(CH₃)–COOH</text>
  <rect x="322" y="150" width="280" height="50" rx="12" class="hi"/>
  <text x="462" y="172" text-anchor="middle" class="lbl">–CO–NH– is the peptide bond</text>
  <text x="462" y="190" text-anchor="middle" class="note">an amide linkage</text>
  <text x="320" y="252" text-anchor="middle" class="lbl-s">The –OH comes from glycine’s carboxyl group and the –H from alanine’s amino group.</text>
  <text x="320" y="274" text-anchor="middle" class="lbl-s">The free –NH₂ end on the left is the N-terminal end; the free –COOH end is C-terminal.</text>
  <text x="320" y="296" text-anchor="middle" class="lbl-s">Hydrolysis with acid or alkali reverses the reaction and regenerates the two amino acids.</text>
</svg>'''},
                {"t": "p", "h": r"<b>Structure of proteins.</b> Proteins have four levels of organisation. The <b>primary structure</b> is the sequence of amino acids along the polypeptide chain, held together by peptide bonds; it is the order written from the N-terminal end to the C-terminal end and is specific to each protein. The <b>secondary structure</b> is the regular coiling or folding of the chain by hydrogen bonds between the $\ce{C=O}$ of one peptide link and the $\ce{N-H}$ of another. In the <b>α-helix</b> the chain coils into a right-handed spiral held by intramolecular hydrogen bonds between residues about four places apart; in the <b>β-pleated sheet</b> two or more portions of the chain lie side by side in a zigzag sheet, held by hydrogen bonds between adjacent chains. The <b>tertiary structure</b> is the overall three-dimensional shape of a single folded chain, stabilised by <b>disulphide bridges</b> between cysteine residues, hydrophobic interactions, hydrogen bonds and electrostatic attractions between side-chain groups. The <b>quaternary structure</b> is the way several folded chains (subunits) assemble into one functional protein: haemoglobin has four subunits, two α and two β chains, each carrying a haem group."},
                {"t": "p", "h": r"<b>Fibrous and globular proteins.</b> <b>Fibrous proteins</b> are long, thread-like molecules with chains lying parallel and cross-linked, insoluble in water, and suited to a structural role: keratin in hair, nails, wool and horn; collagen in tendon, skin and bone; fibroin in silk. <b>Globular proteins</b> are folded into compact, roughly spherical shapes, soluble in water, and carry out a functional role: albumin in egg white, haemoglobin in blood, enzymes such as trypsin, and antibodies. <b>Denaturation</b> is the loss of secondary and tertiary structure caused by heat, strong acid or alkali, urea, detergents or heavy-metal salts. The weak hydrogen bonds and other interactions holding the fold give way and the molecule uncoils; the <b>primary structure is unchanged</b> because peptide bonds are not broken. Biological activity is lost. The classic example is the coagulation of egg white when it is boiled: the clear, soluble albumin turns into an insoluble white solid. Curdling of milk by lactic acid or rennin is another denaturation."},
                {"t": "recall", "q": r"When egg white is boiled it turns white and solid. What is this change called, and why does the protein’s primary structure survive it?", "a": r"It is <b>denaturation</b>. Heat breaks the hydrogen bonds, hydrophobic interactions and other weak forces that hold the secondary and tertiary structure, so the globular protein uncoils and aggregates into an insoluble mass. The peptide bonds that form the primary structure are covalent and are not broken by boiling, so the amino acid sequence remains the same."},
                {"t": "warn", "title": "Common slip", "h": r"Use the right word for each level. The <b>primary</b> structure is the amino acid sequence (peptide bonds); the <b>secondary</b> structure is α-helix and β-sheet (hydrogen bonds along the backbone); the <b>tertiary</b> structure is the overall 3-D fold (disulphide bridges and side-chain interactions); the <b>quaternary</b> structure needs more than one polypeptide chain. Denaturation destroys secondary, tertiary and quaternary structure, <b>not</b> the primary structure."},
            ],
        },
        {
            "id": "enzymes-and-vitamins",
            "kicker": "10.4",
            "title": "Enzymes and vitamins",
            "blocks": [
                {"t": "p", "h": r"<b>Enzymes</b> are biological catalysts — almost all of them globular proteins — that speed up the reactions of living cells without being consumed. Each enzyme is highly <b>specific</b>: it catalyses one reaction or acts on one kind of substrate. The substrate fits into a small region of the folded protein called the <b>active site</b>, like a key in a lock (or, more accurately, like a key that moulds the lock slightly as it enters). The substrate is held there by weak interactions and the enzyme lowers the activation energy of the reaction; the products are released and the enzyme is free to act again. Common examples are <b>invertase</b> (sucrose → glucose + fructose), <b>maltase</b> (maltose → glucose), <b>urease</b> (urea → ammonia + carbon dioxide), <b>pepsin</b> and <b>trypsin</b> (proteins → peptides) and <b>zymase</b> (glucose → ethanol + carbon dioxide in yeast)."},
                {"t": "p", "h": r"Because an enzyme is a protein, its activity depends on its folded shape. Each enzyme has an <b>optimum temperature</b> and an <b>optimum pH</b>. Raising the temperature speeds up the reaction at first, but beyond the optimum the enzyme denatures and activity falls sharply. pH changes alter the charges on amino acid side chains at the active site: pepsin works best in the strongly acidic stomach (about pH 1.5–2), while trypsin works best in the alkaline small intestine (about pH 8). Many enzymes also need a non-protein helper, called a <b>cofactor</b>. A cofactor may be a metal ion such as $\ce{Zn^2+}$, $\ce{Mg^2+}$ or $\ce{Fe^2+}$, or a small organic molecule called a <b>coenzyme</b>."},
                {"t": "p", "h": r"<b>Coenzymes are often vitamins or vitamin derivatives.</b> $\ce{NAD+}$ (nicotinamide adenine dinucleotide) and $\ce{NADP+}$ are made from nicotinamide (niacin, vitamin B3) and carry hydrogen atoms in oxidation–reduction reactions of metabolism. $\ce{FAD}$ comes from riboflavin (vitamin B2) and also carries hydrogen. Coenzyme A, derived from pantothenic acid (vitamin B5), transfers acetyl and other acyl groups. Thiamine pyrophosphate (from vitamin B1) takes part in decarboxylation of α-keto acids, and pyridoxal phosphate (from vitamin B6) in reactions of amino acids. Because the body uses vitamins to build these coenzymes, a vitamin deficiency shuts down whole metabolic pathways."},
                {"t": "table", "head": ["Vitamin", "Chemical name", "Important sources", "Deficiency disease", "Solubility"], "rows": [
                    ["A", "Retinol (β-carotene is a precursor)", "Fish liver oil, carrots, butter, milk", "Night blindness, xerophthalmia", "Fat"],
                    ["D", "Calciferol", "Sunlight on skin, fish liver oil, egg yolk", "Rickets in children, osteomalacia in adults", "Fat"],
                    ["E", "Tocopherol", "Vegetable oils, wheat germ oil, green leafy vegetables", "Rare; increased fragility of red blood cells", "Fat"],
                    ["K", "Phylloquinone", "Green leafy vegetables; also made by gut bacteria", "Prolonged bleeding (blood clotting is impaired)", "Fat"],
                    ["C", "Ascorbic acid", "Amla (Indian gooseberry), citrus fruits, tomatoes, green vegetables", "Scurvy (bleeding gums, slow wound healing)", "Water"],
                    ["B1", "Thiamine", "Cereals, yeast, pulses, milk", "Beriberi", "Water"],
                    ["B2", "Riboflavin", "Milk, eggs, liver, green vegetables", "Ariboflavinosis (cracked lips, sore tongue)", "Water"],
                    ["B12", "Cyanocobalamin", "Liver, milk, eggs, fish (not present in plants)", "Pernicious anaemia", "Water"],
                ], "cap": "Vitamins are organic compounds needed in small amounts for normal growth and health; they are not sources of energy. Deficiency of niacin (vitamin B3) causes pellagra."},
                {"t": "key", "title": "Fat-soluble versus water-soluble", "h": r"<b>Fat-soluble</b> vitamins A, D, E and K are absorbed with dietary fats and stored in the liver and adipose tissue, so they need not be supplied every single day but can accumulate to toxic levels if taken in excess. <b>Water-soluble</b> vitamins (the B group and C) dissolve in water, are largely excreted in urine and must be supplied regularly in the diet. Vitamin B12 is the exception among the B vitamins in that it is stored in the liver for a long time."},
                {"t": "warn", "title": "Common slip", "h": r"Vitamins are <b>catalysts and coenzymes, not fuels</b> — they supply no energy, although the coenzymes they form are essential for releasing energy from food. Also, cooking destroys vitamin C and some B vitamins, which is why raw fruits and vegetables are valuable in the diet; vitamin D is unusual because it can be made in the skin from a precursor in sunlight."},
                {"t": "check", "q": r"Which vitamin is fat-soluble and essential for blood clotting?", "opts": ["Vitamin A", "Vitamin C", "Vitamin K", "Vitamin B12"], "ans": 2, "why": r"Vitamin K (phylloquinone) is needed by the liver to synthesise prothrombin and other clotting factors, so its deficiency causes prolonged bleeding. It is fat-soluble and is obtained from green leafy vegetables and from bacteria in the gut. Vitamin C and B12 are water-soluble; vitamin A is fat-soluble but is needed for vision, not clotting."},
            ],
        },
        {
            "id": "nucleic-acids",
            "kicker": "10.5",
            "title": "Nucleic acids: DNA and RNA",
            "blocks": [
                {"t": "p", "h": r"<b>Nucleic acids</b> are the biopolymers that store and transmit genetic information. They are made of repeating units called <b>nucleotides</b>. A nucleotide has three parts: a five-carbon sugar (pentose), a nitrogen-containing base and a phosphate group. A base joined to a sugar by a β-glycosidic bond gives a <b>nucleoside</b>; adding a phosphate group through a phosphoester bond gives a <b>nucleotide</b>. For example, adenine + ribose gives adenosine (a nucleoside), and adenosine + phosphate gives adenosine monophosphate, AMP (a nucleotide). The sugar is D-ribose in RNA and 2-deoxy-D-ribose — with one oxygen fewer at C2′ — in DNA. The bases are bicyclic <b>purines</b> — adenine (A) and guanine (G) — and monocyclic <b>pyrimidines</b> — cytosine (C), uracil (U) and thymine (T). DNA contains A, G, C and T; RNA contains A, G, C and U, with uracil in place of thymine."},
                {"t": "fig", "cap": r"A schematic of the DNA double helix opened out into a ladder. The two sugar–phosphate chains run antiparallel (one 5′→3′, the other 3′→5′); adenine pairs with thymine through two hydrogen bonds and guanine pairs with cytosine through three.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="DNA double helix schematic with base pairs adenine-thymine and guanine-cytosine">
  <text x="320" y="24" text-anchor="middle" class="lbl">DNA: two antiparallel chains held together by base pairing</text>
  <line x1="140" y1="38" x2="140" y2="274" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>
  <line x1="500" y1="38" x2="500" y2="274" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>
  <text x="126" y="46" text-anchor="middle" class="lbl">5′</text>
  <text x="126" y="282" text-anchor="middle" class="lbl">3′</text>
  <text x="514" y="46" text-anchor="middle" class="lbl">3′</text>
  <text x="514" y="282" text-anchor="middle" class="lbl">5′</text>
  <text x="108" y="170" text-anchor="middle" class="lbl-s" transform="rotate(-90 108 170)">sugar–phosphate backbone</text>
  <text x="534" y="170" text-anchor="middle" class="lbl-s" transform="rotate(90 534 170)">sugar–phosphate backbone</text>
  <line x1="140" y1="78" x2="156" y2="78" class="thin"/>
  <line x1="484" y1="78" x2="500" y2="78" class="thin"/>
  <rect x="156" y="61" width="136" height="34" rx="9" class="accfill"/>
  <text x="224" y="84" text-anchor="middle" class="big">A</text>
  <rect x="348" y="61" width="136" height="34" rx="9" class="hi"/>
  <text x="416" y="84" text-anchor="middle" class="big">T</text>
  <line x1="296" y1="71" x2="344" y2="71" class="accd"/>
  <line x1="296" y1="85" x2="344" y2="85" class="accd"/>
  <rect x="156" y="107" width="136" height="34" rx="9" class="accfill"/>
  <text x="224" y="130" text-anchor="middle" class="big">G</text>
  <rect x="348" y="107" width="136" height="34" rx="9" class="hi"/>
  <text x="416" y="130" text-anchor="middle" class="big">C</text>
  <line x1="296" y1="116" x2="344" y2="116" class="accd"/>
  <line x1="296" y1="124" x2="344" y2="124" class="accd"/>
  <line x1="296" y1="132" x2="344" y2="132" class="accd"/>
  <rect x="156" y="153" width="136" height="34" rx="9" class="hi"/>
  <text x="224" y="176" text-anchor="middle" class="big">T</text>
  <rect x="348" y="153" width="136" height="34" rx="9" class="accfill"/>
  <text x="416" y="176" text-anchor="middle" class="big">A</text>
  <line x1="296" y1="163" x2="344" y2="163" class="accd"/>
  <line x1="296" y1="177" x2="344" y2="177" class="accd"/>
  <rect x="156" y="199" width="136" height="34" rx="9" class="hi"/>
  <text x="224" y="222" text-anchor="middle" class="big">C</text>
  <rect x="348" y="199" width="136" height="34" rx="9" class="accfill"/>
  <text x="416" y="222" text-anchor="middle" class="big">G</text>
  <line x1="296" y1="208" x2="344" y2="208" class="accd"/>
  <line x1="296" y1="216" x2="344" y2="216" class="accd"/>
  <line x1="296" y1="224" x2="344" y2="224" class="accd"/>
  <rect x="156" y="245" width="136" height="34" rx="9" class="accfill"/>
  <text x="224" y="268" text-anchor="middle" class="big">A</text>
  <rect x="348" y="245" width="136" height="34" rx="9" class="hi"/>
  <text x="416" y="268" text-anchor="middle" class="big">T</text>
  <line x1="296" y1="255" x2="344" y2="255" class="accd"/>
  <line x1="296" y1="269" x2="344" y2="269" class="accd"/>
  <text x="320" y="304" text-anchor="middle" class="lbl-s">A = T : two hydrogen bonds        G ≡ C : three hydrogen bonds</text>
  <text x="320" y="326" text-anchor="middle" class="note">purines (A, G, two rings) pair with pyrimidines (T, C, one ring)</text>
</svg>'''},
                {"t": "p", "h": r"<b>The double helix.</b> The three-dimensional structure of DNA was proposed by Watson and Crick in 1953 using the X-ray diffraction data of Wilkins and Franklin. DNA consists of two polynucleotide strands wound around one another in a right-handed <b>double helix</b>. The two strands are <b>antiparallel</b>: one runs in the 5′→3′ direction and the other in the 3′→5′ direction. The sugar–phosphate chains form the backbone on the outside, and the bases point inward, perpendicular to the axis. A base on one strand pairs with a base on the other through hydrogen bonds: <b>adenine always pairs with thymine</b> by two hydrogen bonds, and <b>guanine always pairs with cytosine</b> by three. A purine is always paired with a pyrimidine, so the helical diameter stays constant. One complete turn of the helix is 3.4 nm long and contains about ten base pairs, giving a rise of about 0.34 nm per base pair. The specificity of base pairing is the basis of accurate copying of DNA during replication."},
                {"t": "formula", "tex": r"\frac{[\ce{A}]}{[\ce{T}]} = 1 \qquad \frac{[\ce{G}]}{[\ce{C}]} = 1 \qquad [\ce{A}] + [\ce{G}] = [\ce{T}] + [\ce{C}]", "note": r"<b>Chargaff’s rule</b> for double-stranded DNA: the amount of adenine equals thymine, the amount of guanine equals cytosine, and total purines equal total pyrimidines. It follows directly from A–T and G–C base pairing. The rule does not apply to single-stranded nucleic acids."},
                {"t": "table", "head": ["Feature", "DNA", "RNA"], "rows": [
                    ["Pentose sugar", "2-Deoxy-D-ribose (no OH at C2′)", "D-Ribose (OH at C2′)"],
                    ["Bases", "Adenine, guanine, cytosine, thymine", "Adenine, guanine, cytosine, uracil"],
                    ["Strands", "Usually double-stranded double helix", "Usually single-stranded, folded in places"],
                    ["Location", "Mainly nucleus (also mitochondria and chloroplasts)", "Mainly cytoplasm and ribosomes"],
                    ["Stability and function", "More stable; stores hereditary information", "Less stable; carries and translates the genetic message"],
                ], "cap": "Two differences make all the others inevitable: thymine instead of uracil, and deoxyribose instead of ribose. RNA’s extra 2′-OH group also makes it more easily hydrolysed than DNA."},
                {"t": "ex", "title": "Using Chargaff’s rule", "q": r"A sample of double-stranded DNA contains 28% adenine. Calculate the percentage of thymine, guanine and cytosine in the sample, and state the rules you use.", "steps": [
                    {"h": r"<b>Adenine pairs with thymine.</b> By Chargaff’s rule, $[\ce{A}] = [\ce{T}]$. So thymine is also $28\%$."},
                    {"h": r"<b>Find the remaining bases.</b> A + T account for $28 + 28 = 56\%$ of the bases. The remaining $100 - 56 = 44\%$ is shared equally between guanine and cytosine: $[\ce{G}] = [\ce{C}]$."},
                    {"h": r"<b>Divide by two.</b> $[\ce{G}] = [\ce{C}] = 44 / 2 = 22\%$."},
                ], "ans": r"$[\ce{T}] = 28\%$, $[\ce{G}] = 22\%$, $[\ce{C}] = 22\%$. Check: purines $= 28 + 22 = 50\%$ and pyrimidines $= 28 + 22 = 50\%$."},
                {"t": "p", "h": r"<b>RNA and its types.</b> RNA is a single-stranded polynucleotide, though it folds back on itself in places. Three main types are found in cells. <b>mRNA (messenger RNA)</b> is formed in the nucleus during transcription; it carries the genetic message from DNA to the ribosome for protein synthesis, and its base sequence is read in groups of three called codons. <b>tRNA (transfer RNA)</b>, the smallest type, has a clover-leaf structure with an anticodon loop that reads the codon on mRNA and an end that carries the matching amino acid; it acts as an adapter between the language of nucleotides and the language of amino acids. <b>rRNA (ribosomal RNA)</b> is associated with ribosomal proteins to form ribosomes, the sites of protein synthesis. Together, replication (DNA → DNA), transcription (DNA → RNA) and translation (RNA → protein) form the flow of genetic information in cells. Some viruses use RNA as their genetic material, and certain RNA molecules can even act as enzymes (ribozymes), showing that proteins are not the only biological catalysts."},
                {"t": "check", "q": "Which nitrogenous base is found in DNA but not in RNA?", "opts": ["Uracil", "Thymine", "Adenine", "Guanine"], "ans": 1, "why": r"DNA contains the bases adenine, guanine, cytosine and thymine. RNA contains uracil in place of thymine; uracil is therefore absent from normal DNA, and thymine is absent from RNA."},
                {"t": "warn", "title": "Common slip", "h": r"In DNA base pairing, A pairs with T and G pairs with C. In RNA, A pairs with U (two hydrogen bonds) and G still pairs with C. Do not write “A pairs with T” inside an RNA molecule, and remember that the 5′→3′ sequence of one DNA strand is complementary to the 3′→5′ sequence of its partner, not identical to it."},
            ],
        },
    ],
    "recap": [
        {"term": "Carbohydrates", "text": r"Polyhydroxy aldehydes or ketones; glucose is an aldohexose, $\ce{CH2OH(CHOH)4CHO}$, existing mainly as α- or β-D-glucopyranose; reducing sugar."},
        {"term": "Disaccharides", "text": r"Sucrose: α-1,2, non-reducing, hydrolysis gives invert sugar; maltose: α-1,4, reducing; lactose: β-1,4 (galactose–glucose), reducing."},
        {"term": "Polysaccharides", "text": r"Starch: amylose (α-1,4, straight) + amylopectin (α-1,4 with α-1,6 branches); glycogen: highly branched animal storage; cellulose: β-1,4, structural, not digested by humans."},
        {"term": "Amino acids and proteins", "text": r"Zwitterion $\ce{H3N+-CHR-COO-}$; amphoteric; peptide bond $\ce{-CO-NH-}$. Primary = sequence; secondary = α-helix/β-sheet (H-bonds); tertiary = 3-D fold (disulphide bridges, etc.); quaternary = several subunits."},
        {"term": "Enzymes and vitamins", "text": r"Enzymes are protein catalysts with an active site and optimum T and pH; coenzymes such as $\ce{NAD+}$, $\ce{FAD}$ and coenzyme A are vitamin derivatives. Fat-soluble: A, D, E, K; water-soluble: B complex, C."},
        {"term": "Nucleic acids", "text": r"Nucleotide = base + pentose + phosphate; DNA: deoxyribose, A/T/G/C, double helix, A=T (2 H-bonds), G≡C (3 H-bonds), Chargaff’s rule; RNA: ribose, A/U/G/C, mRNA, tRNA, rRNA."},
    ],
    "bank": {
        "mcq": [
            {"q": "Which of the following is a ketohexose?", "opts": ["Glucose", "Fructose", "Ribose", "Sucrose"], "ans": 1, "why": r"Fructose has six carbons and a ketone group at C2 in its open-chain form, $\ce{CH2OHCO(CHOH)3CH2OH}$, so it is a ketohexose. Glucose is an aldohexose, ribose is an aldopentose and sucrose is a disaccharide."},
            {"q": "The glycosidic linkage between glucose units in cellulose is:", "opts": ["α-1,4", "α-1,6", "β-1,4", "β-1,2"], "ans": 2, "why": r"Cellulose is a straight-chain polymer of β-D-glucopyranose units joined by β-1,4-glycosidic bonds. Starch (amylose) uses α-1,4 links, and the branch points of amylopectin and glycogen use α-1,6 links."},
            {"q": "Which of the following is not an essential amino acid?", "opts": ["Glycine", "Valine", "Leucine", "Lysine"], "ans": 0, "why": r"Glycine is the simplest amino acid, $\ce{H2N-CH2-COOH}$, and can be synthesised by the body, so it is non-essential. Valine, leucine and lysine cannot be made in adequate amounts and must be supplied in the diet."},
            {"q": "Deficiency of vitamin B12 causes:", "opts": ["Scurvy", "Rickets", "Beriberi", "Pernicious anaemia"], "ans": 3, "why": r"Vitamin B12 (cyanocobalamin) is needed for the normal production of red blood cells; its deficiency causes pernicious anaemia. Scurvy is due to vitamin C deficiency, rickets to vitamin D and beriberi to vitamin B1."},
            {"q": "Which of the following is a nucleoside?", "opts": ["Adenine", "Adenosine monophosphate (AMP)", "Adenosine", "Adenosine triphosphate (ATP)"], "ans": 2, "why": r"A nucleoside is a nitrogenous base linked to a pentose sugar only. Adenosine is adenine + ribose. Adenine is a free base; AMP and ATP are nucleotides because they contain one and three phosphate groups respectively."},
        ],
        "ar": [
            {"assertion": "Sucrose is a non-reducing sugar.", "reason": "Both anomeric carbons of sucrose are involved in the glycosidic linkage between α-D-glucose and β-D-fructose.", "ans": 0, "why": r"Both statements are true and the reason explains the assertion. Sucrose has an α-1,2 linkage joining C1 of glucose to C2 of fructose, so no free hemiacetal group is available to open to an aldehyde, and sucrose does not reduce Tollens’ or Fehling’s reagent."},
            {"assertion": "Denaturation of a protein destroys its primary structure.", "reason": "Denaturation breaks the hydrogen bonds and other interactions that hold the secondary and tertiary structures together.", "ans": 3, "why": r"The assertion is false, but the reason is true. Denaturation disrupts secondary and tertiary structure (and quaternary structure if present) by breaking hydrogen bonds, hydrophobic interactions and similar weak forces, but the peptide bonds of the primary structure remain intact."},
        ],
        "vsa": [
            {"q": "What is the difference between a nucleoside and a nucleotide? Give one example of each.", "a": r"A <b>nucleoside</b> consists of a nitrogenous base linked to a pentose sugar by a β-glycosidic bond; example: adenosine (adenine + ribose). A <b>nucleotide</b> is a nucleoside in which the sugar is esterified with a phosphate group through a phosphoester bond; example: adenosine monophosphate (AMP)."},
            {"q": r"Write the zwitterionic structure of glycine and explain why amino acids are amphoteric.", "a": r"In aqueous solution glycine exists as the zwitterion $\ce{H3N+-CH2-COO-}$, with a positive charge on nitrogen and a negative charge on the carboxylate oxygen. The $\ce{-NH3+}$ group can donate a proton, so glycine behaves as an acid, and the $\ce{-COO-}$ group can accept a proton, so it behaves as a base. For example, in acid it becomes the cation $\ce{H3N+-CH2-COOH}$ and in alkali the anion $\ce{H2N-CH2-COO-}$. That is why amino acids are amphoteric."},
            {"q": "What are the differences between amylose and amylopectin?", "a": r"Both are components of starch and both are polymers of α-D-glucose. <b>Amylose</b> is the straight-chain, comparatively water-soluble component (about 15–20% of starch); its glucose units are joined only by α-1,4-glycosidic bonds. <b>Amylopectin</b> is the branched, water-insoluble component (about 80–85%); it has α-1,4 links along the chains and α-1,6 links at the branch points."},
        ],
        "sa": [
            {"q": "What is a reducing sugar? Explain why glucose is reducing while sucrose is not. What is mutarotation?", "a": r"A reducing sugar has a free aldehyde or hemiacetal group that can be oxidised, so it reduces Tollens’ reagent and Fehling’s solution. Glucose is a reducing sugar because in solution its cyclic α- and β-forms open through the small amount of open-chain aldehyde ($\ce{CHO}$ at C1), which is oxidised to gluconic acid. Sucrose is non-reducing because its glycosidic bond joins C1 of glucose to C2 of fructose (α-1,2); both anomeric carbons are locked, so no aldehyde can be generated. <b>Mutarotation</b> is the gradual change in specific rotation when a freshly prepared solution of α-D-glucopyranose ($+111^\circ$) or β-D-glucopyranose ($+19.2^\circ$) equilibrates through the open-chain form in water to give the equilibrium value of $+52.5^\circ$."},
            {"q": "Describe the primary, secondary and tertiary structures of proteins, giving the interactions that stabilise each.", "a": r"<b>Primary structure</b> is the sequence of amino acids in the polypeptide chain, joined by covalent peptide bonds; it is written from the N-terminal to the C-terminal end. <b>Secondary structure</b> is the regular local folding of the chain by hydrogen bonds between the $\ce{C=O}$ of one peptide bond and the $\ce{N-H}$ of another. The α-helix is a right-handed coil stabilised by intramolecular hydrogen bonds; the β-pleated sheet consists of stretched chains lying side by side and held by hydrogen bonds between them. <b>Tertiary structure</b> is the overall three-dimensional folding of a single chain, stabilised by disulphide bridges between cysteine residues, hydrophobic interactions, hydrogen bonds and electrostatic attractions between side chains. (Quaternary structure, for proteins such as haemoglobin, is the assembly of several polypeptide subunits.)"},
            {"q": "What are enzymes? Explain how they act and describe the role of cofactors, giving one example each of a metal-ion cofactor and a coenzyme derived from a vitamin.", "a": r"Enzymes are biological catalysts, almost all of them globular proteins, that greatly increase the rate of specific biochemical reactions without being consumed. The substrate binds to a specific region called the active site, forming an enzyme–substrate complex; the enzyme lowers the activation energy, the products form and leave, and the enzyme is regenerated. Enzymes are specific and have optimum temperature and pH; high temperature or extreme pH denatures them. Many need a non-protein cofactor: a <b>metal ion</b> such as $\ce{Zn^2+}$ (carbonic anhydrase) or $\ce{Mg^2+}$ (many kinases), or an organic <b>coenzyme</b> such as $\ce{NAD+}$, derived from nicotinamide (niacin, vitamin B3), which carries hydrogen in oxidation–reduction reactions. Other examples are $\ce{FAD}$ from riboflavin (B2) and coenzyme A from pantothenic acid."},
        ],
        "la": [
            {"q": r"(a) Explain how the open-chain structure of glucose is established from the following reactions: (i) it forms a pentaacetate, (ii) it gives gluconic acid with bromine water, (iii) it gives saccharic acid with concentrated $\ce{HNO3}$, (iv) it gives n-hexane with HI, (v) it gives a cyanohydrin with HCN. (b) Why is glucose not represented wholly by the open-chain structure? Describe the cyclic forms and mutarotation.", "a": r"(a) (i) Five acetyl groups show five hydroxyl groups. (ii) Bromine water oxidises only the aldehyde group to a carboxyl group, giving gluconic acid, $\ce{CH2OH(CHOH)4COOH}$; this shows an aldehyde at C1. (iii) Concentrated $\ce{HNO3}$ oxidises both the aldehyde and the terminal primary alcohol to carboxyl groups, giving saccharic acid, $\ce{HOOC(CHOH)4COOH}$; this shows a $\ce{CH2OH}$ at the other end. (iv) On heating with HI, all the oxygen is removed and the carbon skeleton appears as n-hexane, showing a straight chain of six carbon atoms. (v) Addition of HCN across the carbonyl group gives a cyanohydrin, confirming the carbonyl (aldehyde) group. Together these give $\ce{CH2OH(CHOH)4CHO}$. (b) In solution glucose exists mainly as a cyclic hemiacetal formed when the C5–OH attacks the C1 aldehyde: α-D-glucopyranose has the anomeric OH at C1 down (trans to the $\ce{CH2OH}$) and β-D-glucopyranose has it up (cis). Only about 0.1% is open-chain, yet this is enough to account for the reducing reactions, because the cyclic forms open to replace the aldehyde as it is used. The two anomers interconvert through the open-chain form; their specific rotations ($+111^\circ$ for α and $+19.2^\circ$ for β) change with time until equilibrium at $+52.5^\circ$ — mutarotation."},
            {"q": r"(a) What are essential and non-essential amino acids? Give two examples of each. (b) What is denaturation of a protein? Explain with an example and state which level of structure is retained. (c) How is a peptide bond formed? Give an example of a dipeptide.", "a": r"(a) <b>Essential amino acids</b> cannot be synthesised by the human body in sufficient amounts and must be taken in the diet; examples are valine and lysine (also leucine, isoleucine, phenylalanine, methionine, threonine, tryptophan). <b>Non-essential amino acids</b> can be synthesised in the body; examples are glycine and alanine (also serine, cysteine, glutamic acid and others). (b) Denaturation is the loss of the biological activity of a protein caused by the disruption of its secondary and tertiary structure by heat, pH change, urea, heavy-metal salts or detergents. Hydrogen bonds, hydrophobic interactions and other weak forces holding the folded shape break, and the chain uncoils and often becomes insoluble. Example: when egg white is boiled, the clear, soluble albumin coagulates into a white solid. The <b>primary structure</b> (the amino acid sequence, held by covalent peptide bonds) is retained. (c) A peptide bond is formed when the carboxyl group of one amino acid reacts with the amino group of another with the loss of a water molecule, giving a $\ce{-CO-NH-}$ linkage. Glycine + alanine gives glycylalanine, $\ce{H2N-CH2-CO-NH-CH(CH3)-COOH}$."},
        ],
        "cb": [
            {"title": "Cane sugar and its hydrolysis", "intro": r"A disaccharide S obtained from sugarcane is non-reducing. On hydrolysis with dilute acid it gives two monosaccharides P and Q. P is an aldohexose that reduces Tollens’ reagent; Q is a ketohexose and is laevorotatory. The specific rotation of S is $+66.5^\circ$, but after hydrolysis the solution is laevorotatory (about $-20^\circ$).", "parts": [
                {"q": "Identify S, P and Q and name the glycosidic linkage in S.", "a": r"S is sucrose, P is D-glucose and Q is D-fructose. Sucrose is α-D-glucopyranosyl-(1→2)-β-D-fructofuranoside: C1 of α-D-glucose is joined to C2 of β-D-fructose by an α-1,2-glycosidic linkage.", "m": 2},
                {"q": "Why is S non-reducing while P is reducing?", "a": r"In sucrose both anomeric carbons — C1 of glucose and C2 of fructose — are involved in the glycosidic bond, so neither ring has a free hemiacetal group that can open to an aldehyde; sucrose is therefore non-reducing. Glucose keeps a free anomeric carbon at C1, which opens to the aldehyde and reduces Tollens’ reagent, so it is a reducing sugar.", "m": 1},
                {"q": "What is the product mixture called and why does the sign of rotation change on hydrolysis?", "a": r"The product mixture is called <b>invert sugar</b>. Sucrose is dextrorotatory ($+66.5^\circ$), but hydrolysis gives equimolar D-glucose ($+52.5^\circ$) and D-fructose ($-92.4^\circ$). The strong laevorotation of fructose outweighs the dextrorotation of glucose, so the net rotation becomes negative (about $-20^\circ$): the sign of rotation is inverted.", "m": 2},
            ]},
        ],
    },
}


from content.chapters.deep.c10 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
