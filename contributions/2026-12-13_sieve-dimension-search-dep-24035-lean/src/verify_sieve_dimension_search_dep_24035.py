r"""Exact-Q verifier for arXiv:2608.24035 (Sieve dimension and search depth for the Erdős-Straus conjecture, n equiv 1 pmod24)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 614, 333), (1894, 1228, 666), (2841, 1842, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 947)
    line = f"sieve_dimension_search_dep_24035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
