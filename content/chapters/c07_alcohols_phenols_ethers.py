CHAPTER = {
    "slug": "alcohols-phenols-and-ethers",
    "number": 7,
    "unit_label": "Unit VII",
    "title": "Alcohols, Phenols and Ethers",
    "marks": 6,
    "minutes": 18,
    "accent": "#b45309",
    "tagline": "Phenols preserve specimens and stain skin white, alcohols sterilise wounds and fuel lamps, and ethers once sent patients to sleep — all through one oxygen atom.",
    "emblem": r'''
<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A benzene ring bearing a bright hydroxyl group">
  <circle cx="120" cy="120" r="104" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.55)" stroke-width="2" stroke-dasharray="4 8"/>
  <path d="M120 62 L170 91 L170 149 L120 178 L70 149 L70 91 Z" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>
  <circle cx="120" cy="120" r="32" fill="none" stroke="rgba(255,255,255,0.55)" stroke-width="4"/>
  <line x1="120" y1="62" x2="120" y2="42" stroke="#e6ff4d" stroke-width="5" stroke-linecap="round"/>
  <circle cx="120" cy="30" r="18" fill="#e6ff4d"/>
  <text x="120" y="37" text-anchor="middle" font-family="Instrument Sans, sans-serif" font-size="18" font-weight="700" fill="#0f1b2d">OH</text>
  <g fill="#fff" opacity="0.8">
    <circle cx="120" cy="120" r="5"/><circle cx="155" cy="99" r="3.2"/><circle cx="85" cy="141" r="3.2"/>
  </g>
  <path d="M50 178 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4 z" fill="#e6ff4d"/>
  <path d="M200 62 l3 6 6 3 -6 3 -3 6 -3 -6 -6 -3 6 -3 z" fill="rgba(255,255,255,0.8)"/>
</svg>''',
    "hook": [
        "A drop of phenol on skin turns it white and numb; a drop of ethanol simply evaporates. Both molecules end in an –OH group, yet one is a weak acid that attacks tissue and the other is the alcohol in a thermometer. The difference is that phenol’s oxygen is joined to a benzene ring, and that ring can share the burden of a negative charge.",
        "Oxygen is the quiet hinge of this chapter. With two single bonds it makes ethers; with one hydrogen it makes alcohols and phenols; and because it is small and electronegative it forms hydrogen bonds that lift boiling points, dissolve sugars and shape proteins. Learn to follow the oxygen and the reactions arrange themselves.",
    ],
    "objectives": [
        "classify and name alcohols, phenols and ethers, and recognise the differences in their structures",
        "explain how hydrogen bonding controls boiling points, solubility and the Lucas test",
        "describe the preparation of alcohols from alkenes, carbonyls, Grignard reagents and fermentation",
        "compare the acidity of alcohols and phenols using resonance and the effects of substituents",
        "devise reaction sequences and distinguishing tests for alcohols, phenols and ethers",
    ],
    "sections": [
        {
            "id": "alcohols-structure-and-preparation",
            "kicker": "7.1",
            "title": "Alcohols: structure, properties and preparation",
            "blocks": [
                {"t": "lead", "h": r"An <b>alcohol</b> contains an –OH group attached to a saturated carbon. A <b>phenol</b> has –OH attached directly to an aromatic ring. An <b>ether</b> has oxygen joined to two carbon groups, $\ce{R-O-R'}$. The three families share an oxygen atom, but the oxygen sits in three different electronic environments — and that changes everything."},
                {"t": "p", "h": r"Alcohols are classified as <b>primary</b>, <b>secondary</b> or <b>tertiary</b> according to the number of carbon atoms attached to the carbon that carries the –OH group. They are also described as monohydric, dihydric or trihydric according to the number of –OH groups. Aromatic compounds such as benzyl alcohol, $\ce{C6H5CH2OH}$, are alcohols, not phenols, because the –OH is on a $sp^3$ carbon outside the ring."},
                {"t": "table", "head": ["Class", "General formula", "Example"], "rows": [
                    ["Primary alcohol", r"$\ce{RCH2OH}$", r"ethanol, $\ce{CH3CH2OH}$"],
                    ["Secondary alcohol", r"$\ce{R2CHOH}$", r"propan-2-ol, $\ce{(CH3)2CHOH}$"],
                    ["Tertiary alcohol", r"$\ce{R3COH}$", r"2-methylpropan-2-ol, $\ce{(CH3)3COH}$"],
                    ["Dihydric alcohol", r"$\ce{HO-R-OH}$", "ethane-1,2-diol (ethylene glycol)"],
                    ["Trihydric alcohol", r"$\ce{HO-R(OH)-OH}$", "propane-1,2,3-triol (glycerol)"],
                    ["Aromatic alcohol", r"$\ce{Ar-CH2OH}$", "benzyl alcohol"],
                    ["Phenol", r"$\ce{Ar-OH}$", r"phenol, $\ce{C6H5OH}$"],
                ], "cap": "Classification is by the carbon that bears the –OH, not by the length of the chain. Glycerol is trihydric; benzyl alcohol is aromatic but still an alcohol."},
                {"t": "p", "h": r"In IUPAC nomenclature the –OH is a suffix: <b>methanol</b>, <b>ethanol</b>, <b>propan-2-ol</b>, <b>2-methylpropan-2-ol</b>, <b>ethane-1,2-diol</b>, <b>propane-1,2,3-triol</b>. Common names are still common in the laboratory: methyl alcohol, ethyl alcohol, isopropyl alcohol, tert-butyl alcohol, ethylene glycol and glycerol. Phenols are named as derivatives of phenol: o-, m- and p-cresol, catechol (benzene-1,2-diol), resorcinol (1,3) and quinol (1,4)."},
                {"t": "key", "title": "Same oxygen, three different jobs", "h": r"In an <b>alcohol</b> the oxygen is attached to an $sp^3$ carbon and one hydrogen: the O–H is weakly acidic and the C–O bond can be broken by HX. In a <b>phenol</b> the oxygen is attached to an $sp^2$ ring carbon; its lone pair is delocalised into the ring, so the O–H is much more acidic and the ring becomes highly reactive to electrophiles. In an <b>ether</b> the oxygen has no hydrogen at all, so it cannot donate a hydrogen bond; it is comparatively inert and is cleaved only by strong acids such as HI."},
                {"t": "p", "h": r"The oxygen of an alcohol is approximately <b>$sp^3$</b> hybridised, with a bent C–O–H angle close to the tetrahedral angle. The O–H bond is strongly polar, so alcohol molecules attract one another through <b>hydrogen bonding</b>. That is why ethanol boils at 351 K while dimethyl ether, with the same formula mass, boils at 248 K and propane at 231 K: only the alcohol can donate a hydrogen bond. Phenol also hydrogen-bonds, but its ring is bulky and only slightly soluble in water (about 8 g per 100 mL). Methanol and ethanol are miscible with water in all proportions; solubility falls as the hydrocarbon chain grows."},
                {"t": "fig", "cap": r"Hydrogen bonding between two ethanol molecules. The partially positive hydrogen of one O–H is attracted to the lone pair on the oxygen of another. These bonds are weak individually but collectively raise the boiling point far above that of an ether of similar mass.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hydrogen bonding between two ethanol molecules">
  <rect x="34" y="38" width="572" height="244" rx="18" class="paper"/>
  <!-- molecule 1 -->
  <text x="76" y="156" class="lbl">C₂H₅</text>
  <line x1="122" y1="150" x2="170" y2="150" class="line"/>
  <text x="175" y="157" class="lbl">O</text>
  <line x1="194" y1="150" x2="232" y2="150" class="line"/>
  <text x="237" y="157" class="lbl">H</text>
  <text x="120" y="124" text-anchor="middle" class="note">ethanol</text>
  <!-- molecule 2 -->
  <text x="238" y="248" class="lbl">H</text>
  <line x1="258" y1="242" x2="292" y2="242" class="line"/>
  <text x="297" y="249" class="lbl">O</text>
  <line x1="316" y1="242" x2="360" y2="242" class="line"/>
  <text x="366" y="249" class="lbl">C₂H₅</text>
  <text x="320" y="282" text-anchor="middle" class="note">a second ethanol molecule</text>
  <!-- h bond -->
  <line x1="244" y1="164" x2="292" y2="228" class="accd"/>
  <text x="322" y="190" class="note">hydrogen bond</text>
  <text x="322" y="206" class="note">O–H···O</text>
  <!-- lone pair dots -->
  <circle cx="181" cy="165" r="2.4" fill="currentColor"/>
  <circle cx="188" cy="170" r="2.4" fill="currentColor"/>
  <text x="320" y="314" text-anchor="middle" class="lbl-s">ethanol, bp 351 K · dimethyl ether, bp 248 K</text>
</svg>'''},
                {"t": "p", "h": r"Alcohols are made in several ways. <b>Hydration of alkenes</b> adds water across the double bond; with an acid catalyst the –OH goes to the more substituted carbon (Markovnikov’s rule), so propene gives propan-2-ol. <b>Hydroboration–oxidation</b> reverses that regiochemistry: propene with diborane followed by alkaline hydrogen peroxide gives propan-1-ol. <b>Reduction of carbonyl compounds</b> turns an aldehyde into a primary alcohol and a ketone into a secondary alcohol, using $\ce{H2/Ni}$, $\ce{NaBH4}$ or $\ce{LiAlH4}$."},
                {"t": "p", "h": r"<b>Grignard reagents</b> are the most versatile route. Formaldehyde gives a primary alcohol, any other aldehyde gives a secondary alcohol, a ketone gives a tertiary alcohol, and carbon dioxide followed by acid gives a carboxylic acid. Industrially, <b>fermentation</b> of glucose by yeast enzymes gives ethanol; the same reaction is the reason a flask of fruit juice eventually smells of alcohol."},
                {"t": "formula", "tex": r"\ce{C6H12O6 ->[zymase] 2C2H5OH + 2CO2}", "note": r"Fermentation of glucose. The temperature is kept around 303–310 K; above about 315 K the enzymes are destroyed. Starch first breaks down to maltose and then to glucose before this step."},
            ],
        },
        {
            "id": "reactions-of-alcohols",
            "kicker": "7.2",
            "title": "Reactions of alcohols and their acidity",
            "blocks": [
                {"t": "lead", "h": r"An alcohol has two reactive sites: the polar O–H bond and the C–O bond. Reagents that attack the hydrogen give alkoxides and esters; reagents that attack the carbon, or remove water, give alkyl halides and alkenes. Oxidation, meanwhile, changes the carbon skeleton’s oxidation state without touching the oxygen."},
                {"t": "p", "h": r"With sodium metal, an alcohol gives hydrogen gas and a <b>sodium alkoxide</b>: $\ce{2C2H5OH + 2Na -> 2C2H5ONa + H2}$. This is the classic test for an acidic hydrogen, and it shows that alcohols are weak acids. The alkoxide ion, $\ce{RO-}$, is a strong base — sodium ethoxide reacts with water to give ethanol and NaOH."},
                {"t": "p", "h": r"Alcohols are weaker acids than water (ethanol $pK_a \approx 16$, water 15.7). The reason is the electron-releasing <b>+I effect</b> of alkyl groups, which pushes electron density onto the alkoxide oxygen and destabilises the negative charge. The more alkyl groups, the less stable the alkoxide: acidity falls in the order <b>methanol > ethanol > propan-2-ol > 2-methylpropan-2-ol</b>. Phenol, with its resonance-stabilised phenoxide, is far more acidic; you will meet it in section 7.3."},
                {"t": "p", "h": r"With a carboxylic acid and a little concentrated sulphuric acid, an alcohol forms an <b>ester</b> — the sweet-smelling compounds responsible for the aroma of pineapple, banana and wintergreen. The reaction is reversible, so water is removed as it forms (or an excess of one reactant is used) to drive it to the right."},
                {"t": "formula", "tex": r"\ce{CH3COOH + C2H5OH <=>[H2SO4] CH3COOC2H5 + H2O}", "note": r"Fischer esterification. The acid catalyst protonates the carbonyl oxygen; the alcohol then attacks the carbonyl carbon, and water is eliminated. Removing water shifts the equilibrium towards the ester."},
                {"t": "p", "h": r"Concentrated sulphuric acid at about 443 K removes water from ethanol and gives ethene: $\ce{C2H5OH ->[conc H2SO4, 443 K] C2H4 + H2O}$. The ease of dehydration follows carbocation stability, $3^\circ > 2^\circ > 1^\circ$; tertiary alcohols dehydrate under much milder conditions. At a lower temperature (about 413 K) with excess alcohol, the product is diethyl ether instead — the same reagent, a different target."},
                {"t": "p", "h": r"Oxidation depends on the class of alcohol. A primary alcohol can be stopped at the aldehyde with a mild reagent such as <b>PCC</b>, or taken all the way to the carboxylic acid with hot acidic permanganate or dichromate. A secondary alcohol gives a ketone. A tertiary alcohol has no hydrogen on the carbinol carbon, so it resists mild oxidation; hot acidic permanganate eventually cleaves the carbon skeleton. Passing the vapour over copper at 573 K <b>dehydrogenates</b> a primary alcohol to an aldehyde and a secondary alcohol to a ketone."},
                {"t": "table", "head": ["Alcohol", "Reagent and condition", "Product"], "rows": [
                    ["Primary", "PCC, room temperature", "Aldehyde"],
                    ["Primary", r"$\ce{KMnO4/H+}$ or $\ce{K2Cr2O7/H+}$, heat", "Carboxylic acid"],
                    ["Primary", "Cu, 573 K", "Aldehyde (dehydrogenation)"],
                    ["Secondary", r"$\ce{KMnO4/H+}$ or $\ce{K2Cr2O7/H+}$", "Ketone"],
                    ["Secondary", "Cu, 573 K", "Ketone (dehydrogenation)"],
                    ["Tertiary", "Mild oxidising agent", "No reaction"],
                ], "cap": "The oxidation state of the carbinol carbon decides the product. Stop a primary alcohol at the aldehyde with PCC; use hot acidic permanganate to reach the acid."},
                {"t": "p", "h": r"The <b>Lucas test</b> distinguishes the three classes of alcohol. The reagent is concentrated HCl with anhydrous $\ce{ZnCl2}$. It converts the alcohol to the alkyl chloride, which is insoluble and appears as a cloudy second layer. Tertiary alcohols react at once, secondary alcohols within about five minutes, and primary alcohols do not react at room temperature (they may react on heating). The order is the order of carbocation stability: $3^\circ > 2^\circ > 1^\circ$."},
                {"t": "ex", "title": "Reading the Lucas test", "q": r"Three unlabelled bottles contain propan-1-ol, propan-2-ol and 2-methylpropan-2-ol. Describe how the Lucas test would identify each, and explain the order of reactivity.", "steps": [
                    {"h": r"Add about 1 mL of Lucas reagent (concentrated HCl + anhydrous $\ce{ZnCl2}$) to a small sample of each and shake. Watch for cloudiness."},
                    {"h": r"<b>2-Methylpropan-2-ol</b> turns cloudy immediately. It forms a stable tertiary carbocation, so ionisation is fast: $\ce{(CH3)3COH + HCl -> (CH3)3CCl + H2O}$."},
                    {"h": r"<b>Propan-2-ol</b> turns cloudy within about five minutes; the secondary carbocation is less stable, so the reaction is slower. <b>Propan-1-ol</b> stays clear at room temperature because a primary carbocation is too unstable; it reacts only on warming."},
                ], "ans": r"Immediate cloudiness = 2-methylpropan-2-ol; cloudiness in about 5 min = propan-2-ol; no cloudiness at room temperature = propan-1-ol. Reactivity follows carbocation stability, $3^\circ > 2^\circ > 1^\circ$."},
                {"t": "check", "q": "Which alcohol reacts fastest with Lucas reagent at room temperature?", "opts": ["Ethanol", "Propan-2-ol", "2-Methylpropan-2-ol", "Methanol"], "ans": 2, "why": r"The Lucas test proceeds through a carbocation. 2-Methylpropan-2-ol gives a tertiary carbocation, the most stable of the four, so it ionises and forms the insoluble chloride almost immediately."},
                {"t": "recall", "q": "Why does a tertiary alcohol dehydrate more easily than a primary alcohol?", "a": r"Dehydration passes through a carbocation. A tertiary carbocation is stabilised by three electron-releasing alkyl groups, so it forms more readily; a primary carbocation is much less stable and requires a higher temperature. Hence the ease of dehydration is $3^\circ > 2^\circ > 1^\circ$."},
            ],
        },
        {
            "id": "phenols-acidity",
            "kicker": "7.3",
            "title": "Phenols: structure, preparation and acidity",
            "blocks": [
                {"t": "lead", "h": r"In phenol the –OH group is attached directly to an $sp^2$ carbon of a benzene ring. The oxygen’s lone pair can overlap with the ring’s π system, so phenol is not just an alcohol with a ring stuck on it. It is a weak acid, it activates the ring towards electrophiles, and it gives a violet colour with neutral ferric chloride."},
                {"t": "list", "items": [
                    r"<b>Dow’s process.</b> Chlorobenzene with aqueous NaOH at 623 K and 300 atm gives sodium phenoxide, which is acidified to phenol.",
                    r"<b>From benzene sulphonic acid.</b> Benzene is sulphonated with concentrated $\ce{H2SO4}$; the sulphonic acid is fused with NaOH and then acidified.",
                    r"<b>Cumene process.</b> Benzene and propene give cumene (isopropylbenzene); oxidation with air gives cumene hydroperoxide, which is cleaved by acid into phenol and acetone.",
                    r"<b>From diazonium salts.</b> Aniline is diazotised with $\ce{NaNO2/HCl}$ at 273–278 K, and the benzenediazonium chloride is warmed with water to give phenol and nitrogen.",
                ]},
                {"t": "p", "h": r"The acidity of phenol comes from the stability of the <b>phenoxide ion</b>. When phenol loses a proton, the negative charge on oxygen is delocalised into the ring by resonance. The charge is shared by the oxygen and the ortho and para carbons, so the ion is much more stable than an alkoxide, where the charge sits on one oxygen. Phenol has $pK_a \approx 10$; ethanol has $pK_a \approx 16$. Phenol is therefore about a million times more acidic than ethanol, though still much weaker than a carboxylic acid ($pK_a \approx 4$–5)."},
                {"t": "fig", "cap": r"Resonance stabilisation of the phenoxide ion. The negative charge is not confined to oxygen: it is delocalised onto the ortho and para carbons of the ring. This dispersal of charge is why phenol is far more acidic than an alcohol.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Resonance structures of the phenoxide ion">
  <text x="320" y="30" text-anchor="middle" class="lbl-s">the negative charge is shared by oxygen and the ring</text>
  <!-- structure A -->
  <text x="120" y="86" text-anchor="middle" class="lbl">O⁻</text>
  <line x1="120" y1="94" x2="120" y2="124" class="line"/>
  <path d="M120 124 L162 148 L162 196 L120 220 L78 196 L78 148 Z" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/>
  <circle cx="120" cy="172" r="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-dasharray="4 4"/>
  <text x="168" y="142" class="lbl" style="fill:var(--accent)">−</text>
  <text x="120" y="250" text-anchor="middle" class="note">ortho</text>
  <!-- structure B -->
  <text x="320" y="86" text-anchor="middle" class="lbl">O⁻</text>
  <line x1="320" y1="94" x2="320" y2="124" class="line"/>
  <path d="M320 124 L362 148 L362 196 L320 220 L278 196 L278 148 Z" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/>
  <circle cx="320" cy="172" r="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-dasharray="4 4"/>
  <text x="320" y="246" text-anchor="middle" class="lbl" style="fill:var(--accent)">−</text>
  <text x="320" y="266" text-anchor="middle" class="note">para</text>
  <!-- structure C -->
  <text x="520" y="86" text-anchor="middle" class="lbl">O⁻</text>
  <line x1="520" y1="94" x2="520" y2="124" class="line"/>
  <path d="M520 124 L562 148 L562 196 L520 220 L478 196 L478 148 Z" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/>
  <circle cx="520" cy="172" r="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-dasharray="4 4"/>
  <text x="472" y="142" text-anchor="end" class="lbl" style="fill:var(--accent)">−</text>
  <text x="520" y="250" text-anchor="middle" class="note">ortho</text>
  <text x="220" y="178" text-anchor="middle" class="big">↔</text>
  <text x="420" y="178" text-anchor="middle" class="big">↔</text>
  <text x="320" y="310" text-anchor="middle" class="note">the more resonance forms, the more stable the ion — and the stronger the acid</text>
</svg>'''},
                {"t": "p", "h": r"Substituents on the ring tune the acidity. <b>Electron-withdrawing groups</b> such as $\ce{-NO2}$ pull electron density away, stabilise the phenoxide further and increase acidity: p-nitrophenol has $pK_a \approx 7.2$, and 2,4,6-trinitrophenol (picric acid) has $pK_a \approx 0.7$. <b>Electron-donating groups</b> such as $\ce{-CH3}$ or $\ce{-OCH3}$ destabilise the phenoxide and decrease acidity: p-cresol is slightly weaker than phenol. The position matters too; an ortho or para nitro group can stabilise the charge by resonance, while a meta nitro group can only use its inductive effect."},
                {"t": "table", "head": ["Reagent", "Alcohol", "Phenol"], "rows": [
                    ["Na metal", "Hydrogen evolved", "Hydrogen evolved"],
                    ["NaOH(aq)", "No reaction", "Dissolves as sodium phenoxide"],
                    ["Na2CO3(aq)", "No reaction", "Dissolves; no CO2 evolved"],
                    ["NaHCO3(aq)", "No reaction", "No reaction"],
                    ["Neutral FeCl3", "No colour", "Violet colour"],
                    ["Br2 water", "No reaction", "White precipitate of 2,4,6-tribromophenol"],
                ], "cap": "Phenol is acidic enough to dissolve in NaOH and Na2CO3, but not acidic enough to displace CO2 from NaHCO3. Carboxylic acids do react with NaHCO3, so this is a useful distinction."},
                {"t": "tip", "title": "Three quick laboratory distinctions", "h": r"<b>Phenol vs alcohol:</b> neutral $\ce{FeCl3}$ gives a violet colour with phenol only. <b>Phenol vs carboxylic acid:</b> test with $\ce{NaHCO3}$ — only the carboxylic acid gives brisk effervescence of $\ce{CO2}$; phenol does not react. <b>Phenol vs ether:</b> phenol evolves hydrogen with sodium metal and gives a white precipitate with bromine water; an ether does neither."},
                {"t": "ex", "title": "Ranking four acids", "q": r"Arrange the following in increasing order of acidity and explain: ethanol, phenol, p-nitrophenol, p-cresol.", "steps": [
                    {"h": r"<b>Ethanol is the weakest.</b> Its conjugate base, ethoxide, has the negative charge localised on one oxygen and destabilised by the +I effect of the ethyl group ($pK_a \approx 16$)."},
                    {"h": r"<b>p-Cresol is next.</b> It has a methyl group that donates electron density and destabilises the phenoxide slightly, so it is a little weaker than phenol ($pK_a \approx 10.2$ vs 10.0)."},
                    {"h": r"<b>Phenol</b> is more acidic than p-cresol because its phenoxide is resonance-stabilised by the ring."},
                    {"h": r"<b>p-Nitrophenol is the strongest.</b> The nitro group withdraws electron density by both –I and –M effects, and the negative charge can be delocalised onto the nitro oxygen atoms, stabilising the ion strongly ($pK_a \approx 7.2$)."},
                ], "ans": r"Ethanol < p-cresol < phenol < p-nitrophenol."},
                {"t": "check", "q": "Which of the following is the most acidic?", "opts": ["Ethanol", "Phenol", "p-Nitrophenol", "p-Cresol"], "ans": 2, "why": r"The nitro group is electron-withdrawing by both inductive and resonance effects. It stabilises the phenoxide ion and shifts the equilibrium towards the anion, so p-nitrophenol is more acidic than phenol. p-Cresol, with an electron-donating methyl group, is slightly less acidic than phenol; ethanol is the weakest of all."},
            ],
        },
        {
            "id": "reactions-of-phenols",
            "kicker": "7.4",
            "title": "Reactions of phenols",
            "blocks": [
                {"t": "lead", "h": r"The –OH group makes phenol both an acid and a powerful activator of its ring. Electrophiles attack the ortho and para positions readily, often without a Lewis acid catalyst, and the same ring can be persuaded to accept carboxyl, formyl, nitro or sulphonic groups under the right conditions."},
                {"t": "p", "h": r"<b>Esterification.</b> Phenol does not react well with a carboxylic acid directly: the phenoxide is a poor nucleophile because its lone pair is delocalised into the ring, and the equilibrium is unfavourable. Instead, phenol is treated with an acid chloride or an acid anhydride, usually in pyridine, to give the ester (phenyl acetate, for example)."},
                {"t": "p", "h": r"<b>Reimer–Tiemann reaction.</b> Phenol with chloroform and aqueous NaOH at about 340 K gives <b>salicylaldehyde</b> (o-hydroxybenzaldehyde). The reagent generates dichlorocarbene, $\ce{:CCl2}$, which attacks the ring; hydrolysis of the intermediate gives the aldehyde. The –OH group directs the new group to the ortho position."},
                {"t": "p", "h": r"<b>Kolbe’s reaction.</b> Sodium phenoxide is heated with $\ce{CO2}$ at about 393 K under 4–7 atm, and the resulting sodium salicylate is acidified to <b>salicylic acid</b> (o-hydroxybenzoic acid). This is the industrial route to the starting material for aspirin."},
                {"t": "p", "h": r"<b>Nitration.</b> Phenol with dilute nitric acid at room temperature gives a mixture of o- and p-nitrophenol. With concentrated nitric acid (and concentrated sulphuric acid) the ring is nitrated three times, giving <b>2,4,6-trinitrophenol</b>, known as picric acid — a strong acid and a powerful explosive."},
                {"t": "warn", "title": "Watch the acid concentration", "h": r"Dilute $\ce{HNO3}$ at room temperature stops at mono-nitration, giving a mixture of o- and p-nitrophenol. Concentrated $\ce{HNO3}$ with concentrated $\ce{H2SO4}$ keeps going and delivers three nitro groups, giving picric acid. If the question asks for p-nitrophenol, do not reach for the concentrated acid."},
                {"t": "p", "h": r"<b>Sulphonation.</b> Concentrated sulphuric acid at 293 K gives o- and p-phenolsulphonic acid; at 373 K the para isomer predominates because it is less sterically crowded and thermodynamically favoured. <b>Halogenation</b> is dramatic: phenol with bromine water immediately gives a white precipitate of <b>2,4,6-tribromophenol</b>. The –OH group activates the ring so strongly that no catalyst is needed, and all three activated positions react."},
                {"t": "p", "h": r"<b>Oxidation.</b> Phenol is easily oxidised. With sodium dichromate and sulphuric acid it gives <b>p-benzoquinone</b>, a yellow compound with two carbonyl groups in a six-membered ring. The ease of oxidation is another consequence of the electron-rich ring."},
                {"t": "ex", "title": "Three conversions from phenol", "q": r"How would you convert phenol into (a) salicylic acid, (b) salicylaldehyde and (c) picric acid? Give the reagent and one essential condition for each.", "steps": [
                    {"h": r"<b>(a) Salicylic acid — Kolbe’s reaction.</b> Treat phenol with aqueous NaOH to make sodium phenoxide, then heat with $\ce{CO2}$ at 393 K and 4–7 atm. Acidify the sodium salicylate: $\ce{C6H5ONa + CO2 ->[393 K] o-NaOC6H4COONa ->[H+] o-HOC6H4COOH}$."},
                    {"h": r"<b>(b) Salicylaldehyde — Reimer–Tiemann reaction.</b> Warm phenol with chloroform and aqueous NaOH at about 340 K. The dichlorocarbene intermediate attacks the ortho position, and hydrolysis gives the aldehyde."},
                    {"h": r"<b>(c) Picric acid — exhaustive nitration.</b> Heat phenol with concentrated nitric acid and concentrated sulphuric acid. Three nitro groups enter at the two ortho positions and the para position, giving 2,4,6-trinitrophenol."},
                ], "ans": r"(a) $\ce{NaOH}$, then $\ce{CO2}$ at 393 K and 4–7 atm, then acid. (b) $\ce{CHCl3}$ + NaOH at 340 K. (c) Concentrated $\ce{HNO3}$ with concentrated $\ce{H2SO4}$."},
                {"t": "recall", "q": "Why does phenol give 2,4,6-tribromophenol with bromine water, while benzene needs a Lewis acid catalyst for bromination?", "a": r"The –OH group is strongly ring-activating: its oxygen donates a lone pair into the ring by resonance, raising the electron density at the ortho and para positions. Electrophilic attack is therefore fast even with the mild electrophile Br2 in water, and all three activated positions react. Benzene has no such activation and needs $\ce{FeBr3}$ to generate a stronger electrophile."},
            ],
        },
        {
            "id": "ethers",
            "kicker": "7.5",
            "title": "Ethers: the quiet oxygen",
            "blocks": [
                {"t": "lead", "h": r"An <b>ether</b> has oxygen bonded to two carbon groups, $\ce{R-O-R'}$. The C–O–C angle is bent (about 111°), and because there is no O–H bond the molecules cannot donate hydrogen bonds. That single missing hydrogen explains their low boiling points, their usefulness as solvents, and their relative inertness."},
                {"t": "p", "h": r"Common names list the two groups followed by “ether”: dimethyl ether, diethyl ether, methyl phenyl ether (anisole). IUPAC names treat the smaller group as an alkoxy substituent: methoxyethane, ethoxyethane, methoxybenzene. In a <b>mixed ether</b> the two groups differ; in a <b>cyclic ether</b> such as tetrahydrofuran (THF) the oxygen is part of a ring."},
                {"t": "p", "h": r"The best laboratory route is <b>Williamson ether synthesis</b>: a sodium alkoxide reacts with a primary alkyl halide in an SN2 reaction. The alkoxide is the nucleophile and the halide is the electrophile. Primary halides work well; secondary halides give some elimination; tertiary halides give almost entirely alkene, because the strong base removes a β-hydrogen instead of substituting."},
                {"t": "formula", "tex": r"\ce{R-X + R'-ONa -> R-O-R' + NaX}", "note": r"Williamson synthesis. Use a primary alkyl halide. For an aryl ether such as anisole, use sodium phenoxide and methyl bromide: $\ce{C6H5ONa + CH3Br -> C6H5OCH3 + NaBr}$."},
                {"t": "p", "h": r"Ethers can also be made by <b>dehydration of alcohols</b>. With concentrated sulphuric acid at about 413 K and an excess of the alcohol, two molecules join with loss of water: $\ce{2C2H5OH ->[conc H2SO4, 413 K] C2H5OC2H5 + H2O}$. At the higher temperature of 443 K the product is ethene instead, so temperature control is essential."},
                {"t": "p", "h": r"<b>Physical properties.</b> Ethers have boiling points close to those of alkanes of similar mass and much lower than isomeric alcohols. Diethyl ether boils at 308 K; ethanol, with the same formula mass, boils at 351 K. Ethers are only slightly soluble in water (diethyl ether dissolves to about 8 g per 100 mL) but mix readily with organic solvents. They are excellent solvents for Grignard reactions because they solvate the magnesium ion without reacting with the reagent."},
                {"t": "p", "h": r"<b>Cleavage by HX.</b> Ethers are cleaved by concentrated HI or HBr. The oxygen is protonated first, and the halide ion then attacks the less hindered carbon in an SN2 step, giving an alcohol and an alkyl halide. With excess HX the alcohol is converted further, so both groups end up as alkyl halides. The order of reactivity is <b>HI > HBr > HCl</b>: iodide is the best nucleophile and H–I is the weakest and most easily broken bond. HCl is rarely used because chloride is a poorer nucleophile and the reaction is slow."},
                {"t": "p", "h": r"With a mixed aryl–alkyl ether such as <b>anisole</b>, cleavage takes a different course. The aryl C–O bond has partial double-bond character and cannot be broken by SN2, so iodide attacks the methyl carbon instead: $\ce{C6H5OCH3 + HI -> C6H5OH + CH3I}$. The products are phenol and iodomethane, not iodobenzene and methanol."},
                {"t": "fig", "cap": r"A scheme for identifying an unknown oxygen-containing compound. Sodium metal separates ethers (no hydrogen) from alcohols and phenols. Neutral ferric chloride then identifies phenol, and the Lucas or iodoform test classifies the alcohol.", "svg": r'''<svg class="fg" viewBox="0 0 640 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Flowchart for distinguishing alcohols, phenols and ethers">
  <defs>
    <marker id="c07-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="20" y="20" width="150" height="52" rx="10" class="soft"/>
  <text x="95" y="42" text-anchor="middle" class="lbl">unknown</text>
  <text x="95" y="59" text-anchor="middle" class="note">C, H, O compound</text>
  <rect x="245" y="20" width="150" height="52" rx="10" class="paper"/>
  <text x="320" y="42" text-anchor="middle" class="lbl">add Na metal</text>
  <text x="320" y="59" text-anchor="middle" class="note">test for O–H</text>
  <rect x="450" y="20" width="170" height="52" rx="10" class="paper"/>
  <text x="535" y="42" text-anchor="middle" class="lbl">H₂ evolved</text>
  <text x="535" y="59" text-anchor="middle" class="note">alcohol or phenol</text>
  <rect x="450" y="112" width="170" height="52" rx="10" class="paper"/>
  <text x="535" y="134" text-anchor="middle" class="lbl">no H₂</text>
  <text x="535" y="151" text-anchor="middle" class="note">ether</text>
  <rect x="245" y="112" width="150" height="52" rx="10" class="paper"/>
  <text x="320" y="134" text-anchor="middle" class="lbl">add FeCl₃</text>
  <text x="320" y="151" text-anchor="middle" class="note">neutral solution</text>
  <rect x="20" y="208" width="180" height="52" rx="10" class="accfill"/>
  <text x="110" y="230" text-anchor="middle" class="lbl" style="fill:var(--accent)">violet colour</text>
  <text x="110" y="247" text-anchor="middle" class="note">phenol</text>
  <rect x="245" y="208" width="180" height="52" rx="10" class="paper"/>
  <text x="335" y="230" text-anchor="middle" class="lbl">no colour</text>
  <text x="335" y="247" text-anchor="middle" class="note">alcohol</text>
  <rect x="450" y="208" width="170" height="52" rx="10" class="paper"/>
  <text x="535" y="230" text-anchor="middle" class="lbl">Lucas / iodoform</text>
  <text x="535" y="247" text-anchor="middle" class="note">classify the alcohol</text>
  <path d="M170 46 H239" class="acc" marker-end="url(#c07-arr)"/>
  <path d="M395 46 H444" class="acc" marker-end="url(#c07-arr)"/>
  <path d="M320 72 V106" class="acc" marker-end="url(#c07-arr)"/>
  <path d="M535 72 V92 H420 V138 H401" class="acc" marker-end="url(#c07-arr)"/>
  <path d="M320 164 V202" class="acc" marker-end="url(#c07-arr)"/>
  <path d="M245 138 H110 V202" class="acc" marker-end="url(#c07-arr)"/>
  <path d="M425 234 H444" class="acc" marker-end="url(#c07-arr)"/>
  <text x="320" y="310" text-anchor="middle" class="note">Phenol also gives a white precipitate with bromine water; ethers give neither test.</text>
</svg>'''},
                {"t": "ex", "title": "Why the Williamson route can fail", "q": r"An attempt to prepare tert-butyl methyl ether by treating 2-bromo-2-methylpropane with sodium methoxide gives mainly 2-methylpropene instead of the ether. Explain why, and suggest a Williamson route that does work.", "steps": [
                    {"h": r"<b>Why it fails.</b> 2-Bromo-2-methylpropane is tertiary. Methoxide is a strong base as well as a nucleophile, and the tertiary carbon is too crowded for backside attack. It removes a β-hydrogen instead, giving E2 elimination: $\ce{(CH3)3CBr + CH3O^- -> (CH3)2C=CH2 + CH3OH + Br-}$."},
                    {"h": r"<b>A route that works.</b> Reverse the partners: use sodium tert-butoxide and bromomethane. The halide is now methyl, which is unhindered, and the bulky tert-butoxide can still attack it in an SN2 reaction: $\ce{(CH3)3C-ONa + CH3Br -> (CH3)3C-O-CH3 + NaBr}$."},
                    {"h": r"<b>Rule.</b> In Williamson synthesis, put the bulky group on the alkoxide and the small, unhindered group on the halide. Never use a tertiary halide as the electrophile."},
                ], "ans": r"The tertiary halide undergoes elimination with methoxide. Use sodium tert-butoxide with bromomethane instead; methyl bromide is unhindered and reacts by SN2 to give tert-butyl methyl ether."},
                {"t": "check", "q": "Anisole is treated with excess concentrated HI. The products are:", "opts": ["iodobenzene and methanol", "phenol and iodomethane", "benzene and methanal", "bromobenzene and methane"], "ans": 1, "why": r"The aryl C–O bond has partial double-bond character and is not broken by SN2. Iodide attacks the methyl carbon instead, so the ether splits into phenol and iodomethane. Excess HI does not convert phenol to iodobenzene under these conditions."},
                {"t": "p", "h": r"Ethers are used as solvents, especially diethyl ether for Grignard reactions and for extracting organic compounds from water. Diethyl ether was once used as a general anaesthetic, but it is flammable and causes nausea, so modern anaesthetics have replaced it. Anisole and other aromatic ethers are used in perfumery, and methyl tert-butyl ether (MTBE) was used as a petrol additive to raise the octane rating — until groundwater contamination became a concern. The quiet oxygen, it turns out, does not always stay quiet."},
            ],
        },
    ],
    "recap": [
        {"term": "Alcohols", "text": r"–OH on an $sp^3$ carbon. Hydrogen bonding raises boiling points above ethers and alkanes; solubility falls as the alkyl chain grows."},
        {"term": "Preparation", "text": r"Hydration of alkenes (Markovnikov), hydroboration–oxidation (anti-Markovnikov), reduction of carbonyls, Grignard reagents, fermentation."},
        {"term": "Alcohol acidity", "text": r"Weak acids ($pK_a \approx 16$), weaker than water; order methanol > ethanol > propan-2-ol > tert-butanol because of the +I effect."},
        {"term": "Phenol acidity", "text": r"$pK_a \approx 10$; the phenoxide ion is resonance-stabilised. Electron-withdrawing groups increase acidity (p-nitrophenol), electron-donating groups decrease it (p-cresol)."},
        {"term": "Phenol reactions", "text": r"Reimer–Tiemann gives salicylaldehyde; Kolbe gives salicylic acid; Br2 water gives 2,4,6-tribromophenol; conc. HNO3 gives picric acid."},
        {"term": "Ethers", "text": r"Williamson synthesis uses a primary halide; HI cleavage of anisole gives phenol + CH3I. Reactivity of HX: HI > HBr > HCl."},
    ],
    "bank": {
        "mcq": [
            {"q": "Which of the following is the most acidic?", "opts": ["p-Nitrophenol", "Phenol", "p-Cresol", "Ethanol"], "ans": 0, "why": r"The nitro group withdraws electron density by –I and –M effects and stabilises the phenoxide ion, so p-nitrophenol is more acidic than phenol. p-Cresol has an electron-donating methyl group; ethanol has no resonance stabilisation at all."},
            {"q": r"Phenol is treated with aqueous sodium bicarbonate. What is observed?", "opts": ["Sodium phenoxide and carbon dioxide are formed", "No reaction occurs", "Sodium salicylate is formed", "Sodium benzoate is formed"], "ans": 1, "why": r"Phenol is a weaker acid than carbonic acid ($pK_a$ about 10 vs 6.4), so it cannot displace CO2 from NaHCO3. Carboxylic acids do react with NaHCO3 and give brisk effervescence; this is a standard way to distinguish a phenol from a carboxylic acid."},
            {"q": r"Propan-2-ol is heated with concentrated sulphuric acid at 443 K. The major product is:", "opts": ["Propan-1-ol", "Propanal", "Propene", "Propane"], "ans": 2, "why": r"At 443 K concentrated sulphuric acid dehydrates the alcohol. The secondary carbocation loses a proton from the adjacent carbon to give propene. At a lower temperature (about 413 K) with excess alcohol, the product would be di-isopropyl ether instead."},
            {"q": "Anisole is heated with excess concentrated HI. The products are:", "opts": ["Iodobenzene and methanol", "Benzene and methanal", "Bromobenzene and methane", "Phenol and iodomethane"], "ans": 3, "why": r"The aryl C–O bond is strong and has partial double-bond character, so it is not cleaved. Iodide attacks the methyl carbon, giving phenol and iodomethane."},
            {"q": "The Lucas reagent is:", "opts": ["Concentrated HCl with anhydrous ZnCl2", "Dilute HCl", "Concentrated H2SO4", "NaOH with I2"], "ans": 0, "why": r"Lucas reagent is concentrated hydrochloric acid with anhydrous zinc chloride. It converts alcohols to alkyl chlorides; the cloudiness appears fastest for tertiary alcohols and slowest for primary alcohols."},
        ],
        "ar": [
            {"assertion": "Phenol is more acidic than ethanol.", "reason": "The phenoxide ion is stabilised by resonance, which spreads the negative charge onto the ring.", "ans": 0, "why": r"Both statements are true and the reason explains the assertion. In ethoxide the charge is localised on one oxygen; in phenoxide it is delocalised onto the ortho and para carbons, so phenoxide is much more stable and phenol is the stronger acid."},
            {"assertion": "Ethers have lower boiling points than isomeric alcohols.", "reason": "Ethers are more polar than alcohols and form stronger hydrogen bonds with one another.", "ans": 2, "why": r"The assertion is true, but the reason is false. Ethers have no O–H bond, so they cannot donate hydrogen bonds to one another. Their boiling points are close to those of alkanes of similar mass and much lower than those of alcohols."},
        ],
        "vsa": [
            {"q": "Why does phenol not react with sodium bicarbonate, while acetic acid does?", "a": r"Phenol is a weaker acid ($pK_a \approx 10$) than carbonic acid ($pK_a \approx 6.4$), so it cannot displace carbon dioxide from sodium bicarbonate. Acetic acid ($pK_a \approx 4.8$) is a stronger acid than carbonic acid and reacts with NaHCO3 to give sodium acetate, water and carbon dioxide."},
            {"q": "Write the equation for the Williamson synthesis of anisole.", "a": r"Sodium phenoxide reacts with methyl bromide in an SN2 reaction: $\ce{C6H5ONa + CH3Br -> C6H5OCH3 + NaBr}$. The product is anisole (methoxybenzene). Methyl bromide is used because it is a primary, unhindered halide."},
            {"q": "Why is the boiling point of ethanol higher than that of dimethyl ether?", "a": r"Ethanol has an O–H group and forms intermolecular hydrogen bonds, so its molecules are held together strongly. Dimethyl ether has no O–H group and its molecules interact only through weaker dipole–dipole and van der Waals forces. More energy is needed to separate ethanol molecules, so ethanol boils higher."},
        ],
        "sa": [
            {"q": "Describe the Lucas test for distinguishing primary, secondary and tertiary alcohols. Give the observations and explain the order of reactivity.", "a": r"Lucas reagent is concentrated HCl with anhydrous $\ce{ZnCl2}$. It converts the alcohol into an insoluble alkyl chloride, which appears as a cloudy second layer. A tertiary alcohol turns cloudy immediately, a secondary alcohol within about five minutes, and a primary alcohol does not react at room temperature (it may react on heating). The order follows carbocation stability: $3^\circ > 2^\circ > 1^\circ$, because the rate-determining step is ionisation of the C–OH bond."},
            {"q": "Explain the acidic character of phenol on the basis of resonance. How does a nitro group affect this acidity?", "a": r"Phenol loses a proton to give the phenoxide ion. The negative charge on oxygen is delocalised into the ring by resonance, appearing on the ortho and para carbons, so the ion is stabilised and phenol is a weak acid ($pK_a \approx 10$). A nitro group is electron-withdrawing by both –I and –M effects; it stabilises the phenoxide further by delocalising the negative charge onto the nitro oxygen atoms. p-Nitrophenol is therefore more acidic than phenol ($pK_a \approx 7.2$), and 2,4,6-trinitrophenol (picric acid) is stronger still."},
            {"q": r"How would you carry out the following conversions? (a) Phenol to salicylaldehyde, (b) phenol to picric acid, (c) propan-2-ol to propanone.", "a": r"(a) Reimer–Tiemann reaction: warm phenol with chloroform and aqueous NaOH at about 340 K; the product is o-hydroxybenzaldehyde (salicylaldehyde). (b) Heat phenol with concentrated nitric acid and concentrated sulphuric acid; three nitro groups enter at the two ortho and one para positions, giving 2,4,6-trinitrophenol (picric acid). (c) Oxidise propan-2-ol with acidified $\ce{K2Cr2O7}$ or $\ce{KMnO4}$; the secondary alcohol becomes propanone (acetone)."},
        ],
        "la": [
            {"q": "Starting from benzene, describe two methods for the preparation of phenol. Why is phenol more acidic than ethanol?", "a": r"<b>Cumene process:</b> benzene reacts with propene in the presence of phosphoric acid to give cumene (isopropylbenzene). Cumene is oxidised by air to cumene hydroperoxide, which is cleaved by dilute acid into phenol and acetone. <b>Dow’s process:</b> benzene is chlorinated with $\ce{Cl2/FeCl3}$ to chlorobenzene; chlorobenzene is heated with aqueous NaOH at 623 K and 300 atm to give sodium phenoxide, which is acidified to phenol. <b>Acidity:</b> phenol loses a proton to form the phenoxide ion, whose negative charge is delocalised onto the ortho and para carbons by resonance. This delocalisation stabilises the ion strongly. Ethoxide has no such resonance; its charge is localised on one oxygen and is destabilised by the +I effect of the ethyl group. Hence phenol ($pK_a \approx 10$) is far more acidic than ethanol ($pK_a \approx 16$)."},
            {"q": "Discuss the cleavage of ethers by hydrogen halides. Why is HI preferred? What happens when anisole is treated with HI? Explain the limitation of the Williamson synthesis.", "a": r"Ethers are cleaved by concentrated HX. The oxygen is protonated, and $\ce{X-}$ attacks the less hindered carbon in an SN2 step, giving an alcohol and an alkyl halide; with excess HX, both alkyl groups become alkyl halides. Reactivity is HI > HBr > HCl because iodide is the best nucleophile and the H–I bond is the weakest, so HI is preferred. Anisole ($\ce{C6H5OCH3}$) with HI gives phenol and iodomethane: the aryl C–O bond has partial double-bond character and cannot be broken by SN2, so iodide attacks the methyl carbon instead. In Williamson synthesis, $\ce{R-X + R'-ONa -> R-O-R' + NaX}$, the halide must be primary. Secondary halides give some elimination, and tertiary halides give almost entirely alkene because the alkoxide acts as a strong base. Bulky groups should therefore be placed on the alkoxide, not on the halide."},
        ],
        "cb": [
            {"title": "From cumene to a bottle of phenol", "intro": r"Phenol is made on a large scale by the cumene process and is used to make plastics, antiseptics and aspirin. A sample of pure phenol is a colourless, crystalline solid that turns pink on exposure to air and gives a violet colour with neutral ferric chloride.", "parts": [
                {"q": "Write the sequence of reactions for the cumene process, naming the intermediate formed after oxidation.", "a": r"Benzene reacts with propene in the presence of phosphoric acid to give cumene (isopropylbenzene). Cumene is oxidised by air to cumene hydroperoxide, $\ce{C6H5C(CH3)2OOH}$. Treatment of the hydroperoxide with dilute acid cleaves it into phenol and acetone: $\ce{C6H5C(CH3)2OOH ->[H+] C6H5OH + (CH3)2CO}$.", "m": 2},
                {"q": "Explain why phenol is more acidic than ethanol.", "a": r"Phenol forms a phenoxide ion whose negative charge is delocalised into the ring by resonance, onto the ortho and para carbons. This stabilises the ion and makes phenol a weak acid ($pK_a \approx 10$). Ethoxide has the charge localised on one oxygen and is destabilised by the +I effect of the ethyl group, so ethanol is much weaker ($pK_a \approx 16$).", "m": 1},
                {"q": "Give two chemical tests that would distinguish phenol from ethanol.", "a": r"(i) Neutral ferric chloride: phenol gives a violet colour, ethanol gives no colour. (ii) Bromine water: phenol gives a white precipitate of 2,4,6-tribromophenol, ethanol does not. Sodium metal gives hydrogen with both, so it does not distinguish them.", "m": 1},
            ]},
        ],
    },
}


from content.chapters.deep.c07 import EXTRA as _AUTO_EXTRA

CHAPTER["sections"].extend(_AUTO_EXTRA)
