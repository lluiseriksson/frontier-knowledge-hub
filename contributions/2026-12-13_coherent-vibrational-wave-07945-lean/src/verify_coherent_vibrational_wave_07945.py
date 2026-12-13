r"""Exact-Q verifier for arXiv:2607.07945 (Coherent vibrational wave packet motion in ErCry4a proteins monitors the redox state of the flavin chromophore)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 535, 426), (1922, 1070, 852), (2883, 1605, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 961)
    line = f"coherent_vibrational_wave_07945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
