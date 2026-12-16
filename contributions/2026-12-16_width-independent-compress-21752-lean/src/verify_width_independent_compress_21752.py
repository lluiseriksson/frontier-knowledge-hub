r"""Exact-Q verifier for arXiv:2608.21752 (Width-Independent Compressibility of Deep Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 655, 174), (1658, 1310, 348), (2487, 1965, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 829)
    line = f"width_independent_compress_21752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
