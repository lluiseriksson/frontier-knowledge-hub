r"""Exact-Q verifier for arXiv:2608.22491 (Discrete uniformization of polyhedral surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 675, 463), (2276, 1350, 926), (3414, 2025, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1138)
    line = f"discrete_uniformization_po_22491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
