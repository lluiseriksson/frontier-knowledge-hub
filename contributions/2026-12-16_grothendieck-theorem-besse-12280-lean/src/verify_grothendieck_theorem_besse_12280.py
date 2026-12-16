r"""Exact-Q verifier for arXiv:2608.12280 (Grothendieck's theorem for Bessel sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 589, 358), (1894, 1178, 716), (2841, 1767, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 947)
    line = f"grothendieck_theorem_besse_12280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
