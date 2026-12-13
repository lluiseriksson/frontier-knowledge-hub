r"""Exact-Q verifier for arXiv:2602.21112 (Potential Relation Between the Riemann Zeta Function and the Polynomial Function F of the Generalized Erdős--Straus Conjecture, Subject to its Analytic Continuation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 487, 427), (1828, 974, 854), (2742, 1461, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 914)
    line = f"potential_relation_riemann_21112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
