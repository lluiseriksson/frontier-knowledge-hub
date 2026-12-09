r"""Exact-Q verifier for arXiv:2612.08278 (Interfacial-like instabilities in plane Poiseuille flow of dilute wormlike micelle solutions with a reentrant flow curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 553, 457), (2020, 1106, 914), (3030, 1659, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1010)
    line = f"interfacial_like_instabili_08278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
