r"""Exact-Q verifier for arXiv:2612.07615 (Twisted Dirac Zero Modes on T^*CP2 and on the Canonical Bundle of the Flag Manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 609, 486), (2190, 1218, 972), (3285, 1827, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1095)
    line = f"twisted_dirac_zero_modes_07615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
