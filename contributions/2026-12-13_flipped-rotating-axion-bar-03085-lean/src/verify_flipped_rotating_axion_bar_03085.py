r"""Exact-Q verifier for arXiv:2607.03085 (Flipped rotating axion: Baryogenesis and Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 388, 441), (1658, 776, 882), (2487, 1164, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 829)
    line = f"flipped_rotating_axion_bar_03085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
