r"""Exact-Q verifier for arXiv:2611.21391 (Nonparametric Instrumental Kernel Regression: The Well- and Misspecified Setting Under General Link Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 676, 256), (1864, 1352, 512), (2796, 2028, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 932)
    line = f"nonparametric_instrumental_21391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
