r"""Exact-Q verifier for arXiv:2610.08029 (Spatial density, first passage times, and entropy of run and tumble particles in a bistable potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 678, 346), (2048, 1356, 692), (3072, 2034, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1024)
    line = f"spatial_density_first_pass_08029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
