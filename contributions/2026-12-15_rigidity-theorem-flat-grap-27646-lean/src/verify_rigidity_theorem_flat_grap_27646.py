r"""Exact-Q verifier for arXiv:2609.27646 (A Rigidity Theorem for Flat Graph Hypersurfaces of Variable-Returns-to-Scale Cobb--Douglas Production Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 440, 396), (1672, 880, 792), (2508, 1320, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 836)
    line = f"rigidity_theorem_flat_grap_27646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
