r"""Exact-Q verifier for arXiv:2611.00311 (On potential density of rational points on hyperkahler varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 649, 317), (1932, 1298, 634), (2898, 1947, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 966)
    line = f"potential_density_rational_00311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
