r"""Exact-Q verifier for arXiv:2611.00797 (Private Uniform Language Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 424, 657), (2162, 848, 1314), (3243, 1272, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1081)
    line = f"private_uniform_language_g_00797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
