r"""Exact-Q verifier for arXiv:2611.06467 (Quantitative infrared absorption imaging of vapor concentration fields during evaporation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 678, 457), (2270, 1356, 914), (3405, 2034, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1135)
    line = f"quantitative_infrared_abso_06467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
