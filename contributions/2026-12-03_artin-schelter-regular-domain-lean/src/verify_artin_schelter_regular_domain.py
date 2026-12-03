"""Exact-Q verifier for Artin-Schelter regular quantum plane commutation, domain property & Hilbert series (arXiv:2612.03454)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Quantum plane A_q = k<x,y>/(yx - q*xy) (AS-regular of gldim 2):
    # Product of two linear forms (a*x + b*y)*(c*x + d*y) = (ac)x^2 + (ad + q*bc)xy + (bd)y^2
    # Commutator coefficient on xy is (1 - q)*(ad - bc)
    q = Fraction(3, 5)
    comm_ok = True
    for a, b, c, d in [(Fraction(1), Fraction(2), Fraction(3), Fraction(4)),
                       (Fraction(2, 3), Fraction(-1, 2), Fraction(5, 4), Fraction(7, 3))]:
        xy_lr = a * d + q * b * c
        xy_rl = c * b + q * d * a
        if xy_lr - xy_rl != (1 - q) * (a * d - b * c):
            comm_ok = False
    ok &= comm_ok
    lines.append(f"quantum_plane_commutator_identity_q={q}: ok={comm_ok}")

    # 2. Domain check on graded components of A_q: product of any two nonzero linear forms is nonzero!
    # Check across all nonzero (a,b), (c,d) in {-2,-1,0,1,2}^2 \ {(0,0)} at q = 2
    q_dom = 2
    dom_ok = True
    vecs = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if (a, b) != (0, 0)]
    for a, b in vecs:
        for c, d in vecs:
            coeff = (a * c, a * d + q_dom * b * c, b * d)
            if coeff == (0, 0, 0):
                dom_ok = False
    ok &= dom_ok
    lines.append(f"quantum_plane_domain_576_pairs_q2={dom_ok}")

    # 3. AS-regular global dimension d = 2, 3, 4 Hilbert series H_d(t) = 1/(1-t)^d:
    # Exact binomial coefficients and (1-t)^d * H_d(t) = 1 recurrence annihilation
    h3 = [(n + 1) * (n + 2) // 2 for n in range(15)]
    rec3_ok = all(h3[n + 3] - 3 * h3[n + 2] + 3 * h3[n + 1] - h3[n] == 0 for n in range(12))
    h4 = [(n + 1) * (n + 2) * (n + 3) // 6 for n in range(15)]
    rec4_ok = all(h4[n + 4] - 4 * h4[n + 3] + 6 * h4[n + 2] - 4 * h4[n + 1] + h4[n] == 0 for n in range(11))
    ok &= (rec3_ok and rec4_ok)
    lines.append(f"as_regular_hilbert_series: gldim3_rec={rec3_ok} gldim4_rec={rec4_ok} h3[:6]={h3[:6]}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
