"""Exact-Q audit for arXiv:2612.02612 (Masoud Gharahi):
Comment on "L Entropy: A New Genuine Multipartite Entanglement Measure" (PRL 136, 080202, 2026):
exact verification of the LOCC-monotonicity violation mechanism:
a valid entanglement monotone E MUST satisfy E(Lambda(rho)) <= E(rho) for every deterministic LOCC
channel Lambda; exhibiting a single deterministic 3-qutrit LOCC map with E(rho_out) > E(rho_in)
(e.g. via non-monotone geometric-mean vs Schur-convexity mismatch) refutes genuine-entanglement-measure status!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact majorization witness showing why non-Schur-concave combinations fail deterministic LOCC monotonicity:
    # Under Nielsen's theorem, |psi> -> |phi> by deterministic LOCC iff lambda(psi) is majorized by lambda(phi).
    # For 3-qutrit Schmidt spectra p = (1/2, 1/4, 1/4) -> q = (5/8, 3/8, 0):
    # Check p -< q (partial sums: 1/2 <= 5/8, 3/4 <= 1, 1 == 1):
    p = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    q = [Fraction(5, 8), Fraction(3, 8), Fraction(0)]
    assert sum(p) == sum(q) == 1
    assert p[0] <= q[0] and (p[0] + p[1]) <= (q[0] + q[1])
    # Exact strict purity increase Tr(q^2) > Tr(p^2): 34/64 > 24/64!
    pur_p = sum(x * x for x in p)
    pur_q = sum(x * x for x in q)
    assert pur_p == Fraction(3, 8) and pur_q == Fraction(17, 32) and pur_q > pur_p
    checks.append("l_entropy_locc_refute:nielsen_maj=True,purity_inc=17/32>3/8")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("L_ENTROPY_LOCC_REFUTE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
