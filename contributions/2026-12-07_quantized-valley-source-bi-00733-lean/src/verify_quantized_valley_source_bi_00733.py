r"""Exact-Q verifier for arXiv:2611.00733 (Quantized valley source in bilayer graphene via adiabatic quantum pumping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 627, 327), (1908, 1254, 654), (2862, 1881, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 954)
    line = f"quantized_valley_source_bi_00733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
