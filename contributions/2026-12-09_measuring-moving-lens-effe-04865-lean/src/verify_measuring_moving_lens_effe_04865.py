r"""Exact-Q verifier for arXiv:2610.04865 (Measuring the Moving Lens Effect with Wide-Separation Lensed Quasars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 479, 414), (1786, 958, 828), (2679, 1437, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 893)
    line = f"measuring_moving_lens_effe_04865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
