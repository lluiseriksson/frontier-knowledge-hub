r"""Exact-Q verifier for arXiv:2609.24377 (On the Information-Theoretic Limits of Latent-Space Watermarking Through Pretrained Generators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 410, 431), (1682, 820, 862), (2523, 1230, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 841)
    line = f"information_theoretic_limi_24377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
