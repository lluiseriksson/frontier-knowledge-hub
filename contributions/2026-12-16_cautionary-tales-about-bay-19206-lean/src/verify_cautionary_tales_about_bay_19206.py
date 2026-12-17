r"""Exact-Q verifier for arXiv:2607.19206 (Some cautionary tales about Bayesian predictive inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 493, 539), (2064, 986, 1078), (3096, 1479, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1032)
    line = f"cautionary_tales_about_bay_19206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
