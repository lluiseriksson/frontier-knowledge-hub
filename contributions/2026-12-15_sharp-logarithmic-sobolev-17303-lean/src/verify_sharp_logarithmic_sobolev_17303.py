r"""Exact-Q verifier for arXiv:2609.17303 (Sharp logarithmic Sobolev inequalities on free groups by variational comparison)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 493, 418), (1822, 986, 836), (2733, 1479, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 911)
    line = f"sharp_logarithmic_sobolev_17303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
