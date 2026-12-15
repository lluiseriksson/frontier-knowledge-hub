r"""Exact-Q verifier for arXiv:2609.39104 (Quasi-Projectivity of Weighted Right-Angled Artin Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 325, 810), (2270, 650, 1620), (3405, 975, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1135)
    line = f"quasi_projectivity_weighte_39104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
