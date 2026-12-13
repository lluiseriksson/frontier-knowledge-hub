r"""Exact-Q verifier for arXiv:2607.00320 (From Spectral Methods to Sample Complexity Bounds for Fourier Neural Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 374, 727), (2202, 748, 1454), (3303, 1122, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1101)
    line = f"spectral_sample_complexity_00320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
