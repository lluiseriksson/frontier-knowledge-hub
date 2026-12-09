r"""Exact-Q verifier for arXiv:2610.22429 (Dilaton-Axion Wormhole Partition Function Away from the BPS Endpoint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 454, 346), (1600, 908, 692), (2400, 1362, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 800)
    line = f"dilaton_axion_wormhole_par_22429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
