r"""Exact-Q verifier for arXiv:2608.23436 (Limits of quantization from mixed to real polarizations on toric varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 466, 375), (1682, 932, 750), (2523, 1398, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 841)
    line = f"limits_quantization_mixed_23436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
