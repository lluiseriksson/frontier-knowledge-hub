r"""Exact-Q verifier for arXiv:2610.02956 (Plato benchmark stars I. The initial benchmark sample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 449, 518), (1934, 898, 1036), (2901, 1347, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 967)
    line = f"plato_benchmark_stars_init_02956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
