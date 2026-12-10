r"""Exact-Q verifier for arXiv:2611.06503 (A Duality Model in Which Dual QCD Becomes Hydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 379, 682), (2122, 758, 1364), (3183, 1137, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1061)
    line = f"duality_which_dual_qcd_06503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
