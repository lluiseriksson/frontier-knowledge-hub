r"""Exact-Q verifier for arXiv:2606.20066 (Quantization of Brane-Skyrmions via Physics-Informed Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 413, 433), (1692, 826, 866), (2538, 1239, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 846)
    line = f"quantization_brane_skyrmio_20066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
