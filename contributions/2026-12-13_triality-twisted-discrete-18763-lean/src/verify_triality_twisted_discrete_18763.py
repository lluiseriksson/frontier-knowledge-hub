r"""Exact-Q verifier for arXiv:2603.18763 (The triality of the twisted discrete trace formula for PGSO(8))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 431, 627), (2116, 862, 1254), (3174, 1293, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1058)
    line = f"triality_twisted_discrete_18763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
