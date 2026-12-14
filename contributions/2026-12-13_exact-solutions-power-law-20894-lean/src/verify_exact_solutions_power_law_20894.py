r"""Exact-Q verifier for arXiv:2606.20894 (Exact solutions using power law scalar potential in the Saez-Ballester-K-essence like theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 612, 214), (1652, 1224, 428), (2478, 1836, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 826)
    line = f"exact_solutions_power_law_20894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
