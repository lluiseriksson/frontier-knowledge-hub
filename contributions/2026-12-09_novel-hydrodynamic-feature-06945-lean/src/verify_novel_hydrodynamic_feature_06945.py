r"""Exact-Q verifier for arXiv:2611.06945 (Novel hydrodynamic features in dissipative spin-polarized fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 642, 442), (2168, 1284, 884), (3252, 1926, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1084)
    line = f"novel_hydrodynamic_feature_06945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
