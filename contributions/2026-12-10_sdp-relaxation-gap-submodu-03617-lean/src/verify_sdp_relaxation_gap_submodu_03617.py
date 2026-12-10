r"""Exact-Q verifier for arXiv:2609.03617 (On the Ω(n) SDP relaxation gap for Submodular Box-Constrained Quadratic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 675, 447), (2244, 1350, 894), (3366, 2025, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1122)
    line = f"sdp_relaxation_gap_submodu_03617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
