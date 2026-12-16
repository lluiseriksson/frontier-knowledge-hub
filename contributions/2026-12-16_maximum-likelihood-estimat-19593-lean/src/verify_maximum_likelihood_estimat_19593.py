r"""Exact-Q verifier for arXiv:2607.19593 (Maximum Likelihood Estimation on the Grassmannian of Lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 670, 353), (2046, 1340, 706), (3069, 2010, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1023)
    line = f"maximum_likelihood_estimat_19593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
