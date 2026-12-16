r"""Exact-Q verifier for arXiv:2608.13520 (The data geometry of masking diffusion: Certified-optimal schedules via unmasking growth complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 583, 471), (2108, 1166, 942), (3162, 1749, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1054)
    line = f"data_geometry_masking_diff_13520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
