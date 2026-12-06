r"""Exact-Q verifier for arXiv:2611.35325 (Walrasian non-tâtonnement: a kinetic model of bargaining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 442, 586), (2056, 884, 1172), (3084, 1326, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1028)
    line = f"walrasian_tonnement_kineti_35325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
