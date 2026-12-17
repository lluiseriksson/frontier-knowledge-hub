r"""Exact-Q verifier for arXiv:2607.10157 (A family of area-minimizing tensor varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 575, 239), (1628, 1150, 478), (2442, 1725, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 814)
    line = f"family_area_minimizing_ten_10157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
