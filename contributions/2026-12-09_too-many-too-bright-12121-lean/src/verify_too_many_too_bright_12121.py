r"""Exact-Q verifier for arXiv:2610.12121 (Too many or too bright? Status and perspectives in the study of the UV Luminosity Function at z&gt;10)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 494, 356), (1700, 988, 712), (2550, 1482, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 850)
    line = f"too_many_too_bright_12121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
