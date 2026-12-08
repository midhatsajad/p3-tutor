# Sources for lesson 0001: gsi-rock-mass-properties (O1)

Read this session: the 2002 paper (all 8 pages, read as page images from the PDF), the 2013 paper (pages 1-6 of the PDF, as images), and the Rocscience RocData help page on rock mass modulus. The author-hosted copy at d.umn.edu was not needed. Numbers below were also recomputed by hand from the formulas.

## Claims

### Section 0 and general (intact vs rock mass)

1. The generalized Hoek-Brown criterion starts from intact rock properties and reduces them using characteristics of the joints in the rock mass, linked to geology through a classification scheme.
   - Source: Hoek, Carranza-Torres and Corkum 2002, "Hoek-Brown failure criterion - 2002 Edition", https://www.eoas.ubc.ca/courses/eosc433/lecture-material/2002-HoekBrownCriterion.pdf (Introduction).
   - The page says the criterion "started from the properties of intact rock and then introduced factors to reduce these properties" on the basis of joint characteristics.
   - Status: supported.

2. Setting s = 1 describes intact rock; sigma_ci is the uniaxial compressive strength of the intact rock material.
   - Same source, Eq. 1 and its definitions: "s = 1 for intact rock".
   - Status: supported.

### Section 1 (GSI)

3. The 2002 paper does not discuss GSI itself; it says GSI was introduced by Hoek, Wood and Shah and extended by Hoek, Marinos and others, and that its program RocLab includes tables and charts for estimating sigma_ci, mi and GSI.
   - Same source, Introduction and Conclusion.
   - Status: supported. Consequence: the lesson must take the GSI definition and chart axes from the 2013 paper, not the 2002 paper.

4. The GSI chart has two axes: rock mass structure (degree of blockiness / interlocking of rock pieces) and discontinuity surface condition (from very good, rough fresh surfaces, to very poor, slickensided surfaces with soft clay coatings); GSI is estimated from direct visual observation in the field.
   - Source: Hoek, Carter and Diederichs 2013, "Quantification of the Geological Strength Index chart" (ARMA 13-672), https://www.rocscience.com/assets/resources/learning/hoek/2013-Quantification-of-the-GSI-Chart.pdf (Sections 1-3, Figures 2 and 5).
   - Figure 5 labels the chart rows Blocky, Very blocky, Blocky/disturbed/seamy, Disintegrated ("decreasing interlocking") and the columns Very good, Good, Fair, Poor, Very poor ("decreasing surface quality"). The paper says the quantification should not limit the original use, "estimation of GSI values from direct visual observations of the rock conditions in the field".
   - Status: supported. Note the 2013 chart (Fig 5) has four structure rows; the original Hoek-Marinos 2000 chart (Fig 2) has six, including "intact or massive" at the top and "laminated/sheared" at the bottom. The plan's "rows blocky to disintegrated" matches Fig 5 only.

5. The plan's range "GSI 0 to 100": the 2013 Fig 5 contours run 10 to 80 and the scales are quantified to roughly 10 to 85 or so; the 2002 paper uses GSI in formulas with no stated range. The "0 to 100" range is not stated in either paper as read.
   - Status: partly supported (formulas use GSI-100 so GSI = 100 is intact rock in Eq 3-4, where mb = mi and s = 1 at GSI 100, D 0; checked arithmetically). Lesson should say "a number up to 100 for intact rock" with care, or drop "0 to 100".

6. The GSI chart should not be used for intact/massive rock or sparsely jointed rock (strength controlled by laboratory strength, structurally defined blocks or wedges, or brittle spalling), nor for one joint set (highly anisotropic: "do NOT use GSI"), and should be used with caution with two joint sets.
   - 2013 paper, Section 2 items 2-4, Figure 4, and the text inside Figure 5 ("For intact or massive rock with GSI > 75, check for brittle spalling potential... The Hoek-Brown criterion should not be used for either of these conditions").
   - Also: the chart applies to tunnels of about 10 m span and slopes under 20 m high (Fig 5 text); heterogeneous pre-sheared rock such as flysch needs a separate chart (Marinos and Hoek).
   - Status: supported. Supports the plan's one-sentence caution (note it is "structurally controlled failure, one or two joint sets, spalling, flysch", not "schistose" in general; the 2013 paper names flysch and pre-sheared/heterogeneous material).

7. The quantified form is GSI = 1.5 JCond89 + RQD/2 (Eq 1 of 2013 paper), where the surface-condition axis is 1.5 JCond89 (0 to 45) and the block axis is RQD/2 (0 to 40); the authors say it needs more field data before moving "from proposed to recommended".
   - 2013 paper, Section 3 and Section 4, Figure 5.
   - Status: supported. Only a forward-pointing sentence in the plan; "limits" per the paper: one data set (a drill-and-blast tunnel) at the time of writing, and use limits as in item 6.

### Section 2 (D and inputs)

8. D is a factor that depends on the degree of disturbance from blast damage and stress relaxation; it varies from 0 for undisturbed in situ rock masses to 1 for very disturbed rock masses.
   - 2002 paper, text after Eq 5 and Section 7.
   - Status: supported.

9. Table 1 values: excellent quality controlled blasting or TBM excavation gives minimal disturbance in a tunnel, D = 0. Mechanical or hand excavation (no blasting) in poor quality rock masses, D = 0. Where squeezing causes significant floor heave, D = 0.5 with no invert (disturbance can be severe unless a temporary invert is placed). Very poor quality blasting in a hard rock tunnel causes severe local damage extending 2 or 3 m, D = 0.8. Small-scale blasting in civil engineering slopes: D = 0.7 good blasting, D = 1.0 poor blasting. Very large open pit slopes: D = 1.0 production blasting, D = 0.7 mechanical excavation (ripping and dozing).
   - 2002 paper, Table 1 "Guidelines for estimating disturbance factor D" (read from the page image).
   - Status: supported. Important for the plan: the table gives no tunnel case with D = 1. D = 1.0 appears only for slope or open pit cases. The tunnel poor-blasting value is 0.8. The plan's "poor drill-and-blast D = 1" (section 2) and the D = 1 test of the Em factor (section 4) should be reworded: use D = 0.8 for very poor blasting in a tunnel, and say D = 1 is the upper limit of the scale and applies to slope or open pit cases; the D = 1 Em calculation in section 4 is arithmetic only and should be labelled that way. Also the squeezing case: the table says mechanical excavation in poor rock gives D = 0 and squeezing without an invert gives D = 0.5, so the plan's task 2 case ("squeezing ground where mechanical excavation is used") has answer D = 0, or D = 0.5 if floor heave occurs and no temporary invert is placed.

10. The authors say the D values are guidelines only, to be applied with caution as a realistic starting point; if observed excavation performance is better than predicted, D can be adjusted downward.
    - 2002 paper, end of Section 7.
    - Status: supported.

11. Case evidence for D: back analysis of the Mingtan power cavern found a blast damage zone about 2 m around the excavations with equivalent D = 0.7.
    - 2002 paper, Section 7.
    - Status: supported (optional for the lesson).

### Section 3 (mb, s, a, sigma_c)

12. Equations (2002 paper, Eqs 2-6): sigma1' = sigma3' + sigma_ci (mb sigma3'/sigma_ci + s)^a; mb = mi exp((GSI - 100)/(28 - 14D)); s = exp((GSI - 100)/(9 - 3D)); a = 1/2 + (1/6)(e^(-GSI/15) - e^(-20/3)); and the uniaxial compressive strength, from sigma3' = 0, is sigma_c = sigma_ci s^a.
    - Source: 2002 paper, Eqs 2, 3, 4, 5, 6 (read from the page image, not from extracted text).
    - Status: supported. All match the plan's formulas exactly. The paper calls mb "a reduced value of the material constant mi", and s and a "constants for the rock mass". The paper also notes the old "switch" at GSI = 25 was removed so these give continuous transitions over the whole GSI range.

13. Tensile strength is sigma_t = -s sigma_ci / mb (Eq 7). Left out in the plan; noted only for completeness.
    - 2002 paper, Eq 7. Status: supported.

14. The lesson's wording "sigma_c" is the 2002 paper's name for rock mass uniaxial compressive strength (Eq 6). The paper separately defines a global rock mass strength sigma_cm' (Eq 16-17), a different quantity; the plan keeps these apart.
    - 2002 paper, Sections 5 and Eq 17. Status: supported.

15. Worked example 1 (plan section 3): sigma_ci = 80, mi = 17, GSI = 55, D = 0 gives mb = 3.41 (3.409), s = 0.006738, a = 0.5040 (0.50405), sigma_c = 6.4 MPa (6.44), which is 8 percent of intact (8.05).
    - No source has this case; the arithmetic was recomputed by hand from Eqs 3 to 6 and agrees with the plan.
    - Status: supported by calculation (not by a source). The lesson should state it is a constructed illustration.

16. Worked example 2 (plan section 5, the exercise): sigma_ci = 50, mi = 10, GSI = 40, D = 0. Hand recomputation from Eqs 3 to 6 gives mb = 10 exp(-60/28) = 1.173 (planner's 1.12 is wrong), s = exp(-60/9) = 0.001273, a = 0.5114, sigma_c = 50 x 0.001273^0.5114 = 1.65 MPa (about 3.3 percent), Em = 3.98 GPa. This matches the figures given in the task message.
    - The plan lists mb = 1.12 twice (section 5 row and Practice step 1). Both must be corrected to 1.173. Check that no later step carries a value derived from 1.12 (sigma_c does not use mb, so 1.65 MPa and 3.3 percent are unaffected).
    - Status: supported by calculation; planner's mb contradicted.

17. The 2002 paper's example: sigma_ci = 50 MPa, mi = 10, GSI = 45, tunnel at 100 m depth, D = 0 gives an equivalent friction angle of 47.16 degrees and cohesive strength 0.58 MPa; a slope 100 m high with the same basic parameters and D = 1 gives 27.61 degrees and 0.35 MPa.
    - 2002 paper, end of Section 7.
    - Status: supported. Mohr-Coulomb c and phi are outside the plan; the example is useful only to say that the effect of D can be large (the lesson may cite it in one sentence, and should not call it a GSI-40 case).

### Section 4 (deformation modulus)

18. Em (GPa) = (1 - D/2) sqrt(sigma_ci/100) 10^((GSI - 10)/40) (Eq 11 of the 2002 paper, read from the page image: the printed label reads "Em (GPa)"). The paper says the original Hoek-Brown (1997) equation was modified by adding the factor D to allow for blast damage and stress relaxation.
    - 2002 paper, Section 3, Eq 11.
    - Status: supported. Units: Em in GPa as printed.

19. The 100 MPa limit: The 2002 paper's page as read shows no explicit statement that Eq 11 holds only for sigma_ci <= 100 MPa. The Rocscience RocData help page splits the 2002 method at sigma_ci = 100 MPa ("For sigci <= 100 MPa, Equation 4 is used", "For sigci > 100 MPa, Equation 5 is used") and says the modulus is in GPa. The formula equations on that page are images and could not be read, so the above-100 form was not verified here.
    - Rocscience help, "rock mass modulus", https://www.rocscience.com/help/rsdata/documentation/materials/strength-criterion/gsi-calculator/rock-mass-modulus
    - Status: partly supported. A software vendor page supports the 100 MPa split; the 2002 paper itself does not state it. The lesson may say "the formula is for sigma_ci up to about 100 MPa (Rocscience documentation); above that a different form is used", without giving the alternative formula (the plan already leaves it out).

20. Rocscience's page says the 2002 method is "available for comparative purposes" and its use is "no longer recommended"; the generalized Hoek and Diederichs (2006) method is the default and recommended in RocData.
    - Same Rocscience page.
    - Status: supported. This is a limit the lesson should mention honestly: the 2002 Em formula is the primary source for this lesson but later work (Hoek and Diederichs 2006) supersedes it in the software. The 2006 paper was not fetched, so nothing about its equations is claimed.

21. Worked example numbers: Em for the section 3 case (sigma_ci 80, GSI 55, D 0) = sqrt(0.8) x 10^(45/40) = 0.8944 x 13.34 = 11.9 GPa; with D = 1 the factor (1 - D/2) = 0.5 gives 5.96 GPa (about 6.0). The exercise case Em = 0.7071 x 10^0.75 = 0.7071 x 5.623 = 3.98 GPa (plan says 4.0, acceptable as rounding).
    - Recomputed by hand from Eq 11. Status: supported by calculation. The D = 1 variant is an arithmetic illustration (see claim 9: Table 1 has no D = 1 tunnel case; a realistic tunnel variant is D = 0.8, which gives factor 0.6 and Em about 7.2 GPa).

22. Why Em rather than lab E: the 2002 paper calls Em "the rock mass modulus of deformation" and relates it to sigma_ci, GSI and D without lab modulus. The paper does not state the engineering reason (convergence or segment loads) that the plan gives.
    - Status: partly supported. The "convergence or segment loads" application is the planner's reasoning; keep it labelled as reasoning or drop it.

### Misconception section

23. "A GSI of 50 means 50 percent of intact strength" is false: for GSI 55, D 0, sigma_ci 80, mi 17 the ratio sigma_c/sigma_ci is about 8 percent, and about 3.3 percent at GSI 40.
    - Calculation from Eq 6; no source states the misconception. Status: supported by calculation.

24. "Intermediate rounding: a is close to 0.5, so s^a is sensitive to s." True arithmetically (a changes little; sigma_c ~ sigma_ci s^a depends on s). No source says this; it is calculation advice.
    - Status: unsupported by any source, supported by arithmetic.

## Failed or unsupported

- Link failures: none. WebFetch could not extract text from either PDF (compressed binary); both PDFs were read as page images through the Read tool from the saved copies, so claims 3 to 21 rest on those images. The d.umn.edu preprint page was not fetched.
- The 2002 paper does not contain a statement of the sigma_ci <= 100 MPa validity limit on the pages read (Eq 11 appears alone, with no limit). Only the Rocscience help page supports the limit (claim 19), and its equations were images that did not load as text.
- The 2002 paper does not define GSI or its chart axes; use the 2013 paper (claim 4).
- The plan's mb = 1.12 is wrong (1.173).
- The plan's "D = 1 for poor drill-and-blast in a tunnel" has no support in Table 1: the tunnel entry for very poor blasting is D = 0.8; D = 1.0 is for slopes and open pits.
- The plan's "GSI 0 to 100" range is not stated by either paper (claim 5).
- The plan's "convergence or segment loads" reason for using Em is not in the sources (claim 22).
- "Squeezing ground with mechanical excavation" in Task 2: Table 1 gives D = 0 for mechanical excavation in poor rock and D = 0.5 for squeezing floor heave without an invert; answer depends on which line the case is built from.
- The plan's description of the GSI chart's rows as "blocky to disintegrated" and columns "surface very good to very poor" is supported only for the 2013 Figure 5 version.
- No community, analogy or masonry-wall claims need a source; they are the writer's own.

## Conditions

- mb, s, a, sigma_c, Em formulas: the 2002 paper's generalized Hoek-Brown criterion for jointed rock masses, with GSI and D as inputs; the chart's use limits apply (not for one joint set, massive or sparsely jointed rock, brittle spalling, structural control; tunnels of about 10 m span). Stated as method, not as illustration.
- Worked example 1 (sigma_ci 80, mi 17, GSI 55, D 0; mb 3.41, s 0.00674, a 0.504, sigma_c 6.4 MPa, Em 11.9 GPa): illustration, an invented case; results rounded to 3 significant figures.
- Exercise (sigma_ci 50, mi 10, GSI 40, D 0): mb 1.173, s 0.001273, a 0.5114, sigma_c 1.65 MPa, Em 3.98 GPa; illustration.
- Percent of intact strength (8 percent, 3.3 percent): illustration, true only for those inputs.
- D values (0, 0.5, 0.7, 0.8, 1.0): Table 1 of the 2002 paper, guidelines only and to be applied with caution; D = 1.0 appears only for slope and open pit cases; the tunnel poor-blasting value is 0.8. Present as guideline values, not rules.
- 2002 paper example (sigma_ci 50, mi 10, GSI 45, 100 m tunnel, D 0 gives phi 47.16 degrees and c 0.58 MPa): paper's illustration, uses Mohr-Coulomb fitting not covered in the lesson.
- Em formula limit sigma_ci <= 100 MPa: per Rocscience documentation, not the 2002 text; and Rocscience says the 2002 modulus method is "no longer recommended" in favour of Hoek and Diederichs 2006; the lesson should state that the formula is the 2002 edition's, in GPa.
- GSI = 1.5 JCond89 + RQD/2: proposed (not yet recommended) in the 2013 paper, checked against one drill-and-blast tunnel data set; forward-pointing sentence only.
- Chart applicability "tunnels of about 10 m span": per the Fig 5 text in the 2013 paper; illustration of scale, one sentence.
