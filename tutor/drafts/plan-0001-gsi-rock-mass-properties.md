# Plan 0001: gsi-rock-mass-properties (O1, 20 minutes)

Workspace state: MISSION.md, NOTES.md, learning-records/ and lessons/ do not exist (fresh learner), so there is no recorded knowledge to build on. The warm-up is a prediction question, not a recall of earlier lessons. The writer should assume a civil/geotechnical background (knows UCS, Mohr-Coulomb, intact rock vs jointed rock) and no GSI.

## Win

By the end the learner can take a described rock mass for a TBM tunnel (intact UCS sigma_ci, mi, a GSI read from the chart, D from Table 1) and compute mb, s, a, the rock mass UCS (sigma_c) and the deformation modulus Em, with every step shown.

## Core

1. GSI as a dial from intact rock to broken rock: two chart axes (block structure, surface condition of discontinuities) give one number 0 to 100; it scales intact strength down to rock mass strength. Why: every later formula takes GSI as input, and reading it sensibly is the judgment the objective needs.
2. The four inputs and the disturbance factor D: sigma_ci and mi are intact-rock properties from lab tests/tables; D (0 to 1) is chosen from Table 1 of the 2002 paper, and D = 0 for a TBM tunnel (minimal disturbance) versus higher for poor drill-and-blast. Why: the learner must pick D and see that it changes the answer.
3. From GSI to strength: mb = mi exp((GSI-100)/(28-14D)), s = exp((GSI-100)/(9-3D)), a = 1/2 + (1/6)(e^(-GSI/15) - e^(-20/3)), and rock mass UCS sigma_c = sigma_ci s^a. Why: the core calculation of the objective.
4. From GSI to stiffness: Em (GPa) = (1 - D/2) sqrt(sigma_ci/100) 10^((GSI-10)/40), valid for sigma_ci <= 100 MPa. Why: the second half of the objective (deformation modulus).

## Left out

- Global rock mass strength sigma_cm and the full Hoek-Brown envelope with sigma3: the objective names rock mass strength via sigma_c from s and a; sigma_cm could go in a later lesson on support design.
- Mohr-Coulomb equivalent c and phi (Eqs. for sigma3max): needed for numerical models, a later lesson.
- Em for sigma_ci > 100 MPa (the alternative formula): mention in one sentence as a validity limit only; no practice on it.
- Tensile strength sigma_t: not asked for; later lesson.
- Quantified GSI = 1.5 JCond89 + RQD/2 (Hoek, Carter, Diederichs 2013): the learner reads GSI off the chart here; one forward-pointing sentence and the link in Go further.
- When the GSI chart should not be used (structurally controlled failure, very anisotropic or schistose/flysch ground): one sentence of caution, full treatment later; RESOURCES.md Gaps notes the Marinos-Hoek charts.
- Tables of mi by rock type: the learner is given mi in the cases; one sentence says it comes from the paper's table.
- Estimating sigma_ci from lab tests and point load: given as data.
- Squeezing ground and tunnel convergence analysis: later application of these properties.
- The GSI chart figure itself: copyrighted, so not redrawn; describe the two axes in words and a small schematic table (rows blocky to disintegrated, columns surface very good to very poor) and link the papers that show it.

## Sections

| # | Section | Idea | Words | Analogy and applied case | Practice that closes it |
|---|---|---|---|---|---|
| 0 | Opening and warm-up | Win; why a rock mass is weaker than a lab core | 250 | Applied: core samples tested at 80 MPa but the TBM drives through jointed rock; prediction question: will the mass UCS be about the same, about half, or a few percent of intact? (answer on demand) | Prediction (recall of general knowledge), reveal |
| 1 | GSI: reading the rock mass | Idea 1 | 450 | Analogy: a stone masonry wall versus a single stone, or a TBM cutterhead seeing blocky versus crushed muck; applied: a tunnel face log described as "very blocky, fair surface" | Decision: given two face descriptions from a TBM drive, pick a GSI range for each and say which axis drove it (hint first, answer on demand) |
| 2 | The inputs and the disturbance factor D | Idea 2 | 450 | Analogy: blasting overbreak damages the rock like cracking a plate before loading it; applied: TBM D = 0 versus poor drill-and-blast D = 1 (Table 1 of the paper) | Decision: choose D for three tunnel cases (TBM; careful blasting; squeezing ground where mechanical excavation is used, per Table 1 wording) and justify |
| 3 | Worked example: mb, s, a and sigma_c | Idea 3 | 550 | Applied: TBM tunnel, sigma_ci = 80 MPa, mi = 17, GSI = 55, D = 0. Full intermediate steps: mb = 17 exp(-45/28) = 3.41; s = exp(-45/9) = exp(-5) = 0.00674; a = 0.5 + (1/6)(e^-3.667 - e^-6.667) = 0.5040; sigma_c = 80 x 0.00674^0.5040 = about 6.4 MPa (8 percent of intact). Meaning of each parameter in one line | Worked calculation: recall check, which parameter is the one that carries D into the strength? |
| 4 | Stiffness: the deformation modulus | Idea 4 | 350 | Worked on the same case: Em = 1 x sqrt(0.8) x 10^(45/40) = 0.894 x 13.34 = about 11.9 GPa. Applied: why Em rather than lab E for predicting convergence or segment loads. Validity note for sigma_ci > 100 MPa | Worked calculation with D effect: same case with D = 1 gives factor 0.5, so Em about 6.0 GPa; learner states the change |
| 5 | Scaffolded exercise | Ideas 2 to 4 together | 550 | TBM tunnel in a weak jointed rock: sigma_ci = 50 MPa, mi = 10, GSI = 40, D = 0. Expected: mb = 1.12, s = 0.00127, a = 0.511, sigma_c = 1.65 MPa (3.3 percent of intact), Em = 4.0 GPa | Scaffolded worked calculation (see Practice) |
| 6 | Summary, own-words prompt, go further | All | 400 | Own-words prompt: explain to a site engineer why the lab UCS cannot be used for support design. Primary source: the 2002 paper; also the 2013 paper; ask the learner whether they want a community (RESOURCES.md has none); reminder to ask follow-ups and that a quiz is ready | Own-words explanation |

Misconception warnings and captions fit inside the section budgets above.

## Practice

- Decision task 1 (section 1): two TBM face descriptions from a mission-style case; the learner picks a GSI range and names the axis that decided it. Hints before the answer.
- Decision task 2 (section 2): choose D for three excavation cases and justify from Table 1. This is the objective's decision on a tunnel case.
- Worked example (sections 3 and 4): one fully worked case with every intermediate number, as PREFERENCES.md asks. Each formula is written with blanks before the numbers go in.
- Scaffolded exercise (section 5), steps fading:
  1. mb: fully done for the learner (mb = 10 exp((40-100)/28) = 1.12).
  2. s: set up (s = exp((GSI-100)/(9-3D)) = exp(__/__)), learner finishes the exponent and value.
  3. a: formula given with blanks, learner fills: a = 1/2 + (1/6)(e^(-GSI/15) - e^(-20/3)).
  4. sigma_c: formula sigma_ci x s^a with blanks, open for the learner.
  5. Em: formula (1 - D/2) sqrt(sigma_ci/100) 10^((GSI-10)/40) with blanks, open for the learner.
  Every open step shows its formula beside it. Two hint buttons: first a nudge toward the method (use natural logs, keep D = 0), second the next concrete step; then the full solution on demand. Hints never give the final numbers.
- Each practice item gives feedback at once, stating why each tempting wrong answer is wrong. These items must not be reused in the quiz; the quiz needs fresh cases (different sigma_ci, mi, GSI, and a D of 0.7 or 1).

## Misconceptions

- Intact lab UCS (sigma_ci) is the strength of the rock the tunnel passes through: sections 0 and 3 (the 80 to 6.4 MPa drop).
- A GSI of 50 means "50 percent of intact strength": section 3 (GSI 55 gives about 8 percent) and the exercise.
- GSI is measured in the lab or from a core test: it is an observation of structure and surface condition at the face or outcrop; section 1.
- D belongs to the rock, so it is fixed for a rock type: it describes the excavation disturbance, set from Table 1; section 2.
- D = 0 means no damage at all and so the modulus ignores the method: section 4 shows D also appears in Em as (1 - D/2).
- The rock mass UCS and the Hoek-Brown s are the same thing: s is a dimensionless parameter; sigma_c = sigma_ci s^a. Section 3.
- Em formula holds for any rock: valid as written for sigma_ci <= 100 MPa only; section 4.
- The GSI chart works for every ground, including strongly layered or structurally controlled failures: one cautionary sentence in section 1.
- Intermediate rounding errors: carry four significant figures until the end (a is close to 0.5, so s^a is sensitive to s); section 3.

## Total

20 minutes, 3,000 words: 250 + 450 + 450 + 550 + 350 + 550 + 400 = 3,000.
