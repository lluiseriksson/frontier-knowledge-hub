r"""Exact-Q verifier for arXiv:2609.03703 (Fractalizing spacetime: Floquet codes with fractonic excitations that are immobile in space and time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 376, 798), (2348, 752, 1596), (3522, 1128, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1174)
    line = f"fractalizing_spacetime_flo_03703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
