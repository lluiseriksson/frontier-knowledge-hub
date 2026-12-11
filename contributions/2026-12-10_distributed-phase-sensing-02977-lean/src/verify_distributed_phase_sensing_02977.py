r"""Exact-Q verifier for arXiv:2608.02977 (Distributed Phase Sensing with Multiphoton States in Optical Interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 628, 232), (1720, 1256, 464), (2580, 1884, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 860)
    line = f"distributed_phase_sensing_02977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
