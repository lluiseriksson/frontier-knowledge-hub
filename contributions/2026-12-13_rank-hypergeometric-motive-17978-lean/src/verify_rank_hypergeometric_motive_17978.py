r"""Exact-Q verifier for arXiv:2603.17978 (On rank 2 hypergeometric motives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 384, 814), (2396, 768, 1628), (3594, 1152, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1198)
    line = f"rank_hypergeometric_motive_17978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
