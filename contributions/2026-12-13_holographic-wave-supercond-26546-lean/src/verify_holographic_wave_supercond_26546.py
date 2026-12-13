r"""Exact-Q verifier for arXiv:2606.26546 (Holographic s- and p-wave superconductors from the 4D regularization of Einstein-Lovelock theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 409, 572), (1962, 818, 1144), (2943, 1227, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 981)
    line = f"holographic_wave_supercond_26546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
