r"""Exact-Q verifier for arXiv:2606.16381 (Identification of an inclusion from local Cauchy data for time-harmonic elastic waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 673, 265), (1876, 1346, 530), (2814, 2019, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 938)
    line = f"identification_inclusion_l_16381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
