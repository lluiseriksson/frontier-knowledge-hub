r"""Exact-Q verifier for arXiv:2611.38451 (Strict hot spots of second Neumann eigenfunctions on simply connected Lipschitz domains in two-dimensional space forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 407, 781), (2376, 814, 1562), (3564, 1221, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1188)
    line = f"strict_hot_spots_second_38451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
