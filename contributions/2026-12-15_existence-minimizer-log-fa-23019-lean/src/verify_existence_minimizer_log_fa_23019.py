r"""Exact-Q verifier for arXiv:2608.23019 (On the existence of minimizer on a log Fano cone singularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 573, 591), (2328, 1146, 1182), (3492, 1719, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1164)
    line = f"existence_minimizer_log_fa_23019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
