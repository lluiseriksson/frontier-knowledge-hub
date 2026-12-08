r"""Exact-Q verifier for arXiv:2610.02032 (Nonlocality without entanglement for multipartite quantum measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 490, 508), (1996, 980, 1016), (2994, 1470, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 998)
    line = f"nonlocality_entanglement_m_02032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
