# Draft day-by-day map for MATH 341 Spring 2027 (D01). Standard library only. Run: python3 _revisions_spring2027/sequence_draft.py
# Each list item is one class day, in order; the assert checks the total against the class-day calendar and that exams fall on the fixed dates.
import datetime as dt
F,L=dt.date(2027,1,27),dt.date(2027,5,14)
NO=[(dt.date(2027,2,27),dt.date(2027,3,7)),(dt.date(2027,3,25),dt.date(2027,3,29))]
d=F;days=[]
while d<=L:
    if d.weekday() in (0,1,2,4) and not any(a<=d<=b for a,b in NO): days.append(d)
    d+=dt.timedelta(1)
U1=[("N1","Course overview; what a DE is; variables, parameters, units; solutions"),
("N1","Classification; IVPs; first-order models (growth, cooling, mixing) with units"),
("N2","Slope fields (slope-field tool); Lab 1 assigned"),
("N2","Separable equations; separable IVPs"),
("N2","Separable models; linear first-order equations (integrating factor)"),
("N2","Linear first-order: IVPs and models with units; interpretation"),
("N2r01","Numerics A: Euler's method by hand and in code; Lab 2 assigned"),
("N2r01","Numerics A: error, step size, order of a method"),
("N2r01","Numerics A: improved Euler, RK4; solve_ivp as a tool; exam-style practice"),
("N3","Autonomous equations; equilibria; phase lines"),
("N3","Stability; phase-line sketching practice; logistic and harvesting models"),
("REV","Review for Exam 1"),("EXAM","Exam 1")]
U2=[("N3","Bifurcation (finishes Notes 3)"),
("N3r01","Existence and uniqueness (Torricelli / empty bucket)"),
("N3r02","Second-order motivation: Newton's law, spring-mass, simple harmonic oscillator"),
("N3r02","Damped oscillator; Euler-Lagrange; nondimensionalization"),
("N4","Linear second-order terminology; constant coefficients: distinct real roots"),
("N4","Complex and repeated roots; damping regimes (oscillator tool)"),
("N4","Nonhomogeneous equations: undetermined coefficients"),
("N5","Variation of parameters"),
("N5","Forced oscillations and resonance"),
("REV","Review for Exam 2"),("EXAM","Exam 2")]
U3=[("N6","Laplace: motivation, definition, transforms from the definition, linearity, table"),
("N6","Derivative formulas; shift property; Heaviside and piecewise functions"),
("N6","Switching property; which property?; inverse transforms and partial fractions"),
("N7","Three-step method; IVPs with distinct, repeated, complex poles"),
("N7","IVPs: forced oscillator (linear x quadratic); discontinuous forcing"),
("N7","Discontinuous forcing (RC, one-hump sine, square pulse)"),
("N7/N8","Laplace worked-problems session (exam-style); impulses and the delta function"),
("N8","IVPs with impulses; transfer function and impulse response"),
("N9","Systems: motivation (Hamilton, second-order to system, populations), notation, units"),
("N9","2x2 linear algebra: matrix and matrix-vector products, inverse, determinant, trace"),
("N9","Solving 2x2 linear systems (Cramer, inverse); linear independence"),
("N9","Eigenvalues and eigenvectors of 2x2 matrices (real and complex)"),
("REV","Review for Exam 3"),("EXAM","Exam 3")]
U4=[("N10","Eigenvalue problem for x' = Ax; real distinct eigenvalues"),
("N10","Complex eigenvalues: real solutions"),
("N10","Repeated eigenvalues; general solutions and IVPs"),
("N10","Eigenvalues/eigenvectors worked-problems session (exam-style, complex case)"),
("N11","Phase plane for linear systems; nullclines; sketching"),
("N11","Trace-determinant classification (phase-plane tool); Lab 4 assigned"),
("N11","Phase portraits practice; stability"),
("N12","Nonlinear systems: equilibria, nullclines, population models"),
("N12","Linearization and the Jacobian; Lab 5 assigned"),
("N12","Phase portraits of nonlinear systems"),
("N12r01","Numerics B: methods for systems, solve_ivp, stiffness"),
("N13","Applications of nonlinear systems"),
("REV","Review for Exam 4"),("EXAM","Exam 4")]
END=[("EXTRA","Extra day: additional topic or catch-up"),("EXTRA","Extra day: additional topic or catch-up"),
("FREV","Final exam review"),("FREV","Final exam review")]
seq=U1+U2+U3+U4+END
assert len(seq)==len(days),(len(seq),len(days))
exams={dt.date(2027,2,17),dt.date(2027,3,16),dt.date(2027,4,13),dt.date(2027,5,7)}
for (k,t),d in zip(seq,days):
    if k=="EXAM": assert d in exams,(d,t)
import collections
cnt=collections.Counter(k for k,_ in seq)
rows=[]; wk=None
for i,((k,t),d) in enumerate(zip(seq,days),1):
    rows.append((i,d,k,t))
if __name__=="__main__":
    print(cnt)
    for i,d,k,t in rows: print(f"{i:2d} {d:%a %b %d} {k:7s} {t}")
