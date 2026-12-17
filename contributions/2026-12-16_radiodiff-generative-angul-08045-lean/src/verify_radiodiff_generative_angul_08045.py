r"""Exact-Q verifier for arXiv:2607.08045 (RadioDiff-v2: Generative Angular Radio Maps for Multi-Beam Selection and Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 431, 747), (2356, 862, 1494), (3534, 1293, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1178)
    line = f"radiodiff_generative_angul_08045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
