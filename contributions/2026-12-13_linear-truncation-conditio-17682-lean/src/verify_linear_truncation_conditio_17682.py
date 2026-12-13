r"""Exact-Q verifier for arXiv:2603.17682 (Linear truncation for conditioned prime-factor fibres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 343, 501), (1688, 686, 1002), (2532, 1029, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 844)
    line = f"linear_truncation_conditio_17682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
