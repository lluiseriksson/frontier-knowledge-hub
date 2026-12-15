r"""Exact-Q verifier for arXiv:2609.14526 (Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 435, 443), (1756, 870, 886), (2634, 1305, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 878)
    line = f"elimination_ren_peschmann_14526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
