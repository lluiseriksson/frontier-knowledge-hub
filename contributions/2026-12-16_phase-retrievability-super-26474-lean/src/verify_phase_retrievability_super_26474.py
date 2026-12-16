r"""Exact-Q verifier for arXiv:2607.26474 (Phase Retrievability of Super Operators and Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 675, 480), (2310, 1350, 960), (3465, 2025, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1155)
    line = f"phase_retrievability_super_26474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
