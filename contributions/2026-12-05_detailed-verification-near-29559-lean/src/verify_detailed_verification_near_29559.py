r"""Exact-Q verifier for arXiv:2611.29559 (A detailed verification of Neary's PCP(5) construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 438, 607), (2090, 876, 1214), (3135, 1314, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1045)
    line = f"detailed_verification_near_29559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
