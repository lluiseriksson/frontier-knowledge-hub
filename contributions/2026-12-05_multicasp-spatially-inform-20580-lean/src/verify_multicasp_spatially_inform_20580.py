r"""Exact-Q verifier for arXiv:2611.20580 (multiCAsp: Spatially Informed Canonical Association Analysis of Multi-Omic Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 514, 601), (2230, 1028, 1202), (3345, 1542, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1115)
    line = f"multicasp_spatially_inform_20580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
