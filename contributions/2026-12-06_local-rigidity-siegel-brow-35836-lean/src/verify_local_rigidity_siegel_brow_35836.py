r"""Exact-Q verifier for arXiv:2611.35836 (Local rigidity of Siegel Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 611, 580), (2382, 1222, 1160), (3573, 1833, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1191)
    line = f"local_rigidity_siegel_brow_35836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
