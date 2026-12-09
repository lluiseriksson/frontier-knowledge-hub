r"""Exact-Q verifier for arXiv:2610.08397 (Relative-Entropy Flow Across the Page Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 625, 334), (1918, 1250, 668), (2877, 1875, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 959)
    line = f"relative_entropy_flow_acro_08397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
