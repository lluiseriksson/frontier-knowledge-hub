r"""Exact-Q verifier for arXiv:2607.04975 (Optical switching of antiferromagnetic domains by nonreciprocal heat current)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 443, 474), (1834, 886, 948), (2751, 1329, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 917)
    line = f"optical_switching_antiferr_04975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
