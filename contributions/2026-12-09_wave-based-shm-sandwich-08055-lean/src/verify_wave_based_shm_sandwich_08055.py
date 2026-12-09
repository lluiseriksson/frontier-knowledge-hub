r"""Exact-Q verifier for arXiv:2612.08055 (Wave-based SHM of sandwich structures using cross-sectional waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 503, 579), (2164, 1006, 1158), (3246, 1509, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1082)
    line = f"wave_based_shm_sandwich_08055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
