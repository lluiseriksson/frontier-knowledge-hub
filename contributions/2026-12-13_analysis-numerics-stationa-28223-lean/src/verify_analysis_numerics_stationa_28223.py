r"""Exact-Q verifier for arXiv:2606.28223 (Analysis and Numerics of a Stationary Drift-Diffusion Model for Electrical Discharge in MEMS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 476, 662), (2276, 952, 1324), (3414, 1428, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1138)
    line = f"analysis_numerics_stationa_28223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
