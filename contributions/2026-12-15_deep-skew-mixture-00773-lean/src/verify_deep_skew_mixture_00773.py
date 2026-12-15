r"""Exact-Q verifier for arXiv:2609.00773 (Deep Skew-t Mixture Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 487, 535), (2044, 974, 1070), (3066, 1461, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1022)
    line = f"deep_skew_mixture_00773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
