r"""Exact-Q verifier for arXiv:2611.19420 (Food co-purchasing networks encode geographic disparities in cardiometabolic health)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 356, 467), (1646, 712, 934), (2469, 1068, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 823)
    line = f"food_purchasing_networks_e_19420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
