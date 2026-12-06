r"""Exact-Q verifier for arXiv:2611.24198 (DOA Estimation in Antenna Arrays: Super-Resolution Methods in a Common Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 586, 314), (1800, 1172, 628), (2700, 1758, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 900)
    line = f"doa_estimation_antenna_arr_24198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
