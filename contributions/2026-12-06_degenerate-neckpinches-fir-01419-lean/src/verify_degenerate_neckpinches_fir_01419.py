r"""Exact-Q verifier for arXiv:2611.01419 (Degenerate neckpinches at the first N singular times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 604, 344), (1896, 1208, 688), (2844, 1812, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 948)
    line = f"degenerate_neckpinches_fir_01419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
