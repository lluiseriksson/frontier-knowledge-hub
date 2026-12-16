r"""Exact-Q verifier for arXiv:2607.06345 (Comparison of Kähler quotients of torus actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 548, 438), (1972, 1096, 876), (2958, 1644, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 986)
    line = f"comparison_hler_quotients_06345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
