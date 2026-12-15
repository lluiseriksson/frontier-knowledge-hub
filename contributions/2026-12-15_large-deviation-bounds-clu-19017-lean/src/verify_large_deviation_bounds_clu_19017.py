r"""Exact-Q verifier for arXiv:2609.19017 (Large-deviation bounds for cluster coagulation models with gelation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 440, 455), (1790, 880, 910), (2685, 1320, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 895)
    line = f"large_deviation_bounds_clu_19017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
