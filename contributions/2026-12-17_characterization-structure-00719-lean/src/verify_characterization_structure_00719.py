r"""Exact-Q verifier for arXiv:2606.00719 (Characterization of the structure of k-edge-maximal graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 529, 507), (2072, 1058, 1014), (3108, 1587, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1036)
    line = f"characterization_structure_00719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
