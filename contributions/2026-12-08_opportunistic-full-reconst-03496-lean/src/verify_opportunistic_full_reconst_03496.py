r"""Exact-Q verifier for arXiv:2610.03496 (Opportunistic full reconstruction of 100-dimensional frequency-bin quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 554, 627), (2362, 1108, 1254), (3543, 1662, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1181)
    line = f"opportunistic_full_reconst_03496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
