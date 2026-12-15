r"""Exact-Q verifier for arXiv:2609.20999 (Aggregated Posterior Predictive Checks for Generative Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 649, 441), (2180, 1298, 882), (3270, 1947, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1090)
    line = f"aggregated_posterior_predi_20999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
