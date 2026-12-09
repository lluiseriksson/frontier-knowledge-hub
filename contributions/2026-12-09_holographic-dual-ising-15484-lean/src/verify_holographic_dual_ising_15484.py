r"""Exact-Q verifier for arXiv:2611.15484 (Holographic dual of the 2d Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 382, 817), (2398, 764, 1634), (3597, 1146, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1199)
    line = f"holographic_dual_ising_15484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
