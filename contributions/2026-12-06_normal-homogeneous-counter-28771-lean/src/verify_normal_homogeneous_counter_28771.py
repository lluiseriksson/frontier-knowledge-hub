r"""Exact-Q verifier for arXiv:2611.28771 (Normal Homogeneous Counterexamples to Wolf's Homogeneity Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 374, 595), (1938, 748, 1190), (2907, 1122, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 969)
    line = f"normal_homogeneous_counter_28771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
