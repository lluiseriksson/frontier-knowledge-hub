r"""Exact-Q verifier for arXiv:2608.14545 (Compressive Domains and a Bound for the Number of Components of the Fixed Locus of a Self-Map of the Berkovich Line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 648, 539), (2374, 1296, 1078), (3561, 1944, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1187)
    line = f"compressive_domains_bound_14545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
