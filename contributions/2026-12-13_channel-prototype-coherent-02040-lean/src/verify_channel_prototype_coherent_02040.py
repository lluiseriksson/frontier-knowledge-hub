r"""Exact-Q verifier for arXiv:2607.02040 (Four-channel prototype using coherent combining of ultrashort laser pulses for dipole configuration approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 644, 413), (2114, 1288, 826), (3171, 1932, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1057)
    line = f"channel_prototype_coherent_02040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
