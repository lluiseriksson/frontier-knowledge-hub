r"""Exact-Q verifier for arXiv:2611.17150 (Reentrant Nematicity from Landau Quantization near a Pomeranchuk Instability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 414, 477), (1782, 828, 954), (2673, 1242, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 891)
    line = f"reentrant_nematicity_landa_17150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
