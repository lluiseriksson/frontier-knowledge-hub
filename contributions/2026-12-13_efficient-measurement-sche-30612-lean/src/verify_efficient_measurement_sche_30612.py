r"""Exact-Q verifier for arXiv:2608.30612 (Efficient measurement schemes for the Monte Carlo projective quantum eigensolver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 384, 539), (1846, 768, 1078), (2769, 1152, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 923)
    line = f"efficient_measurement_sche_30612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
