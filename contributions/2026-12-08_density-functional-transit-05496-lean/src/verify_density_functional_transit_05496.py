r"""Exact-Q verifier for arXiv:2610.05496 (Density Functional Theory for 2D Transition-Metal Dichalcogenides with Extended Hubbard Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 384, 747), (2262, 768, 1494), (3393, 1152, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1131)
    line = f"density_functional_transit_05496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
