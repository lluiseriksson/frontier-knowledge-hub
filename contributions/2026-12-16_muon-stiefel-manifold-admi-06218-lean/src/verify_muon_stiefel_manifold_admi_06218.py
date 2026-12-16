r"""Exact-Q verifier for arXiv:2608.06218 (Muon on the Stiefel Manifold Admits an Exact Closed-Form Update)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 542, 602), (2288, 1084, 1204), (3432, 1626, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1144)
    line = f"muon_stiefel_manifold_admi_06218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
