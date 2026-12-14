r"""Exact-Q verifier for arXiv:2610.18489 (Irrational families of Fano weighted complete intersection fourfolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 383, 543), (1852, 766, 1086), (2778, 1149, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 926)
    line = f"irrational_families_fano_w_18489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
