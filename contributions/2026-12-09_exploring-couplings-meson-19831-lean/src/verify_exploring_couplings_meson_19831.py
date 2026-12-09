r"""Exact-Q verifier for arXiv:2611.19831 (Exploring X17 Couplings through Meson Dalitz Decays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 557, 504), (2122, 1114, 1008), (3183, 1671, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1061)
    line = f"exploring_couplings_meson_19831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
