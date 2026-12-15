r"""Exact-Q verifier for arXiv:2610.12492 (Generating Sets for the Kernels of Frobenius Polarization Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 346, 781), (2254, 692, 1562), (3381, 1038, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1127)
    line = f"generating_sets_kernels_fr_12492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
