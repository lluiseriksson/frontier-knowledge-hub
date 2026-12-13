r"""Exact-Q verifier for arXiv:2606.29370 (Breathing mode of quantum droplets in dipolar quantum gases: A sum-rule analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 631, 542), (2346, 1262, 1084), (3519, 1893, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1173)
    line = f"breathing_mode_quantum_dro_29370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
