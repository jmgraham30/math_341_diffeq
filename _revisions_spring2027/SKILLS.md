# Skills list (R04.1) — approved 2026-12-21

Drafted 2026-12-21. Student-facing: each skill starts with a verb and can be assessed. The four learning outcomes in the syllabus (Table 1) stay as they are; the skills sit under them. **Course skills** (C) say what a student can do by the end of the course; **unit skills** (S) say what they can do by each exam. Decided 2026-12-21: the syllabus's four learning outcomes stay unchanged, with the skills listed under them; S3.5 was split so 2x2 eigenvalues/eigenvectors (S3.6) are tracked on their own. The IDs are used in the syllabus (R04.2), study guides, exam blueprints (R05.1), the private exam tags (Q29), the exam-style example labels (R12), and the key-examples and videos pages (R14, R15).

## Course skills

By the end of MATH 341 you should be able to:

| ID | Skill | Syllabus outcome |
|---|---|---|
| C1 | **Model:** turn a description of a changing quantity into a differential equation or system, naming the variables, parameters and their units. | 1, 2 |
| C2 | **Solve:** recognize and solve the standard first-order equations (separable, linear) and second-order linear equations with constant coefficients. | 3 |
| C3 | **Transform:** use Laplace transforms to solve initial value problems, including ones with switched (piecewise) or impulsive forcing. | 3 |
| C4 | **Analyze qualitatively:** describe long-term behavior without a formula, using phase lines, equilibria and stability, bifurcations, phase portraits, nullclines and linearization. | 4 |
| C5 | **Use linear algebra:** use 2x2 matrices, determinants and eigenvalues/eigenvectors to solve and classify linear systems. | 3, 4 |
| C6 | **Approximate:** compute numerical solutions (Euler, modified Euler, RK4, `solve_ivp`), and judge their accuracy and the effect of step size. | 4 |
| C7 | **Interpret and check:** explain what a solution means in context, with units, and check it (units and dimensions, special cases, plots, substitution). | 2 |
| C8 | **Compute:** use Python (in Colab) to explore models, make plots and check hand work. | 2, 4 |

## Unit skills

### Unit 1 — First-order equations (Exam 1, Wed Feb 17)

| ID | Skill | Notes | Assessed in | Course skills |
|---|---|---|---|---|
| S1.1 | Classify a differential equation (order, linear or nonlinear, autonomous), verify a proposed solution, and set up first-order models (growth, cooling, mixing) with consistent units. | 1 | HW1, Exam 1 | C1, C7 |
| S1.2 | Sketch and read slope fields, and draw solution curves through given initial conditions. | 2 | HW1, Lab 1, Exam 1 | C4, C8 |
| S1.3 | Solve separable and linear first-order equations and initial value problems, and interpret the solution of a model in context. | 2 | HW1-HW2, Exam 1 | C2, C7 |
| S1.4 | Carry out Euler's method by hand for a few steps; use modified Euler and RK4 in code; explain how the error changes with step size and what the order of a method means. | 02_r01 | HW2, Lab 2, Exam 1 | C6, C8 |
| S1.5 | Find the equilibria of an autonomous equation, sketch its phase line, classify the stability of each equilibrium, and describe the long-term behavior of solutions. | 3 | Practice set, Exam 1 | C4 |

### Unit 2 — Bifurcation, existence, second-order equations (Exam 2, Tue Mar 16)

| ID | Skill | Notes | Assessed in | Course skills |
|---|---|---|---|---|
| S2.1 | Find bifurcation values of a one-parameter family and sketch a bifurcation diagram; explain what changes at a bifurcation in the model. | 3 | HW3, Exam 2 | C4, C7 |
| S2.2 | Use the existence and uniqueness theorem (continuity of f and its partial derivative) to decide whether an initial value problem has a unique solution, and explain what goes wrong when it fails (Torricelli's law). | 03_r01 | HW3, Exam 2 | C2 |
| S2.3 | Derive a spring-mass or oscillator equation from Newton's law (as a recipe), identify the parameters and their units, and nondimensionalize it. | 03_r02 | HW3, Exam 2 | C1, C7 |
| S2.4 | Solve homogeneous constant-coefficient equations in all three root cases and classify damping (over-, critically, under-damped). | 4 | HW4, Exam 2 | C2, C7 |
| S2.5 | Solve nonhomogeneous equations by undetermined coefficients or variation of parameters, and recognize resonance. | 4-5 | HW4, Exam 2 | C2 |

### Unit 3 — Laplace transforms and 2x2 linear algebra (Exam 3, Tue Apr 13)

| ID | Skill | Notes | Assessed in | Course skills |
|---|---|---|---|---|
| S3.1 | Compute Laplace transforms from the definition and with the table, linearity, the shift property and the switching property; write piecewise functions with Heaviside functions (and back). | 6 | HW5-HW6, Exam 3 | C3 |
| S3.2 | Find inverse transforms: choose the correct partial-fraction form, complete the square, and decide which property (shift or switching) applies. | 6 | HW6, Exam 3 | C3 |
| S3.3 | Solve initial value problems with Laplace transforms, including discontinuous forcing, and interpret the solution of a model in context (a circuit, an oscillator, a mixing or pollution problem). | 7 | HW6, Exam 3 | C3, C7 |
| S3.4 | Solve initial value problems with impulses (delta functions), and find a transfer function and an impulse response. | 8 | HW7, Exam 3 | C3 |
| S3.5 | Rewrite a second-order equation or a two-species model as a first-order system in matrix form, with units; compute 2x2 products, determinants, traces and inverses; and solve 2x2 linear systems (Cramer's rule, inverse). | 9 | HW7, Exam 3 | C1, C5 |
| S3.6 | Find the eigenvalues and eigenvectors of a 2x2 matrix, real and complex, and check them by substitution. | 9 | HW8, Exam 3 (and used throughout Unit 4) | C5, C7 |

### Unit 4 — Linear and nonlinear systems (Exam 4, Fri May 7)

| ID | Skill | Notes | Assessed in | Course skills |
|---|---|---|---|---|
| S4.1 | Solve x' = Ax for real distinct, complex and repeated eigenvalues, writing real-valued general solutions and solving initial value problems. | 10 | HW8, Exam 4 | C5 |
| S4.2 | Classify the equilibrium of a linear system with the trace-determinant plane, sketch its phase portrait using eigenvectors (straight-line solutions, direction of rotation), and describe how it changes with a parameter. | 11 | HW9, Lab 4, Exam 4 | C4, C5 |
| S4.3 | Find the equilibria and nullclines of a nonlinear system, linearize with the Jacobian, classify each equilibrium, and recognize the borderline cases where linearization does not decide. | 12 | HW9, Exam 4 | C4, C5 |
| S4.4 | Sketch and interpret phase portraits of nonlinear models (competing species, predator-prey, epidemics, the pendulum and other oscillators), stating what the long-term behavior means for the system, with units. | 12-13 | HW10, Lab 5, Exam 4 | C4, C7 |
| S4.5 | Compute numerical solutions of systems (Euler by hand, `solve_ivp` in code), recognize stiffness, read `solve_ivp` output, and use simulations to check qualitative conclusions. | 12_r01 | Lab 5, practice, Exam 4 | C6, C8 |

## Checks

- Every unit skill maps to at least one graded assessment. S1.5 and S4.5 are assessed only on exams and labs (their homework is practice, Q36). S4.5's exam items will be reading Python output, since exams are written.
- Every course skill appears in at least two units. C8 (Python) is assessed through labs and homework, and on exams only by reading output.
- C7 (interpret and check) is in every unit, matching the "interpret with units" part of every homework set (R09).
- Exam 3 is widest (S3.1-S3.6): Laplace and the start of linear algebra. R05.1 sets the point split.
- These skills are what the exam blueprints draw from; the final covers all 21.
