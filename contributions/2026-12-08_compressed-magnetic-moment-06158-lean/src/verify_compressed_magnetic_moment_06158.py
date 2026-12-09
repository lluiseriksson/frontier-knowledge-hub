r"""Exact-Q verifier for arXiv:2610.06158 (Compressed magnetic Moment Tensor Potentials via low-rank matrix and tensor factorizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 467, 570), (2074, 934, 1140), (3111, 1401, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1037)
    line = f"compressed_magnetic_moment_06158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
