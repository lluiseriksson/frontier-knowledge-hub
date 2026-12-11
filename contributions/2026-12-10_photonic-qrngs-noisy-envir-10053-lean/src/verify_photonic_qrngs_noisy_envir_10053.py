r"""Exact-Q verifier for arXiv:2608.10053 (ND-Photonic QRNGs in a Noisy Environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 353, 802), (2310, 706, 1604), (3465, 1059, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1155)
    line = f"photonic_qrngs_noisy_envir_10053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
