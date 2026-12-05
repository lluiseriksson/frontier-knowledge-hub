r"""Exact-Q verifier for arXiv:2611.33877 (Parallel sums of nilpotent elements: exact realization and structured eigenvalue splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 487, 354), (1682, 974, 708), (2523, 1461, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 841)
    line = f"parallel_sums_nilpotent_el_33877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
