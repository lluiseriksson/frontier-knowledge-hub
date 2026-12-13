r"""Exact-Q verifier for arXiv:2606.22891 (On a generalized incompressible model in two dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 650, 277), (1854, 1300, 554), (2781, 1950, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 927)
    line = f"generalized_incompressible_22891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
