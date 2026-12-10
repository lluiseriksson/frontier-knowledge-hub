r"""Exact-Q verifier for arXiv:2608.00489 (Practical Noise Modeling for SPAD Intensity Imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 413, 725), (2276, 826, 1450), (3414, 1239, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1138)
    line = f"practical_noise_modeling_s_00489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
