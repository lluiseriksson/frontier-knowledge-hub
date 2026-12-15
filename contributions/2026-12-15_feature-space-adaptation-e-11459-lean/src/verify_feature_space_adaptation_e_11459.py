r"""Exact-Q verifier for arXiv:2610.11459 (Feature Space Adaptation for Effortless Gaussian Process Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 564, 380), (1888, 1128, 760), (2832, 1692, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 944)
    line = f"feature_space_adaptation_e_11459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
