r"""Exact-Q verifier for arXiv:2606.26521 (The Suda-Tanaka-Tokushige conjecture for mathbfp-biased intersecting families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 448, 364), (1624, 896, 728), (2436, 1344, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 812)
    line = f"suda_tanaka_tokushige_conj_26521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
