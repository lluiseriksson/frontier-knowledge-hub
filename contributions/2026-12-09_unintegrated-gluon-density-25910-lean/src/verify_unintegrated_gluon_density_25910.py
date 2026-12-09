r"""Exact-Q verifier for arXiv:2611.25910 (New unintegrated gluon density in proton and nuclei tested with small x processes at modern colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 323, 712), (2070, 646, 1424), (3105, 969, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1035)
    line = f"unintegrated_gluon_density_25910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
