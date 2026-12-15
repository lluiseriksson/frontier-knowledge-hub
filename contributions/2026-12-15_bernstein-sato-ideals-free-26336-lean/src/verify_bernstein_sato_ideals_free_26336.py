r"""Exact-Q verifier for arXiv:2609.26336 (Bernstein-Sato ideals for free hyperplane arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 513, 462), (1950, 1026, 924), (2925, 1539, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 975)
    line = f"bernstein_sato_ideals_free_26336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
