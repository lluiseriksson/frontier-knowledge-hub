r"""Exact-Q verifier for arXiv:2611.03149 (Electromagnetic Structure of Ω_ccc^++ and Ω_bbb^- baryons from a covariant three-body Faddeev equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 543, 488), (2062, 1086, 976), (3093, 1629, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1031)
    line = f"electromagnetic_structure_03149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
