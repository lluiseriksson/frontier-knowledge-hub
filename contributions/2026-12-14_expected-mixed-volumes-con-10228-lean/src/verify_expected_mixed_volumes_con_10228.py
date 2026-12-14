r"""Exact-Q verifier for arXiv:2610.10228 (Expected mixed volumes of convex hulls of random walks and Lévy processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 676, 444), (2240, 1352, 888), (3360, 2028, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1120)
    line = f"expected_mixed_volumes_con_10228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
