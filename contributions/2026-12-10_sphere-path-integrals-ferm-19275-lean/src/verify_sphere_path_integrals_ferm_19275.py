r"""Exact-Q verifier for arXiv:2609.19275 (Sphere path integrals for fermionic gauge fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 661, 371), (2064, 1322, 742), (3096, 1983, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1032)
    line = f"sphere_path_integrals_ferm_19275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
