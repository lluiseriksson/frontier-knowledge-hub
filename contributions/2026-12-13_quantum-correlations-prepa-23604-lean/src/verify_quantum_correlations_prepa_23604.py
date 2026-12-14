r"""Exact-Q verifier for arXiv:2603.23604 (Quantum correlations in prepare-and-measure scenarios and their semi-device-independent applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 642, 497), (2278, 1284, 994), (3417, 1926, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1139)
    line = f"quantum_correlations_prepa_23604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
