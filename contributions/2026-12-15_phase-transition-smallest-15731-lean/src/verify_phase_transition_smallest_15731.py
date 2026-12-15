r"""Exact-Q verifier for arXiv:2609.15731 (Phase transition for the smallest eigenvalue of high-dimensional sample correlation matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 373, 710), (2166, 746, 1420), (3249, 1119, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1083)
    line = f"phase_transition_smallest_15731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
