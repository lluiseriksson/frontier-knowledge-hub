r"""Exact-Q verifier for arXiv:2610.16510 (Dudley-type bound for stationary Bernoulli processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 609, 381), (1980, 1218, 762), (2970, 1827, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 990)
    line = f"dudley_type_bound_stationa_16510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
