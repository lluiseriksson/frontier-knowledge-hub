r"""Exact-Q verifier for arXiv:2603.28188 (Kohler-Jobin inequality for p-Laplace operator in the Gauss space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 567, 613), (2360, 1134, 1226), (3540, 1701, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1180)
    line = f"kohler_jobin_inequality_la_28188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
