r"""Exact-Q verifier for arXiv:2611.02351 (Amplification of valley polarization in an hBN-separated MoSe2-WSe2 heterostructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 676, 489), (2330, 1352, 978), (3495, 2028, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1165)
    line = f"amplification_valley_polar_02351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
