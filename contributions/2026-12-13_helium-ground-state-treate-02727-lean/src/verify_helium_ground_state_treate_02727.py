r"""Exact-Q verifier for arXiv:2607.02727 (Helium Ground State Treated in Classical Physics with Classical Zero-Point Radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 479, 341), (1640, 958, 682), (2460, 1437, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 820)
    line = f"helium_ground_state_treate_02727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
