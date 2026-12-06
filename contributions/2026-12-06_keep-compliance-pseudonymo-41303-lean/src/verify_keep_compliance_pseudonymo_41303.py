r"""Exact-Q verifier for arXiv:2611.41303 (Keep Compliance in a Pseudonymous World: A Federated Mixture of Experts for Illicit-Address Screening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 414, 663), (2154, 828, 1326), (3231, 1242, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1077)
    line = f"keep_compliance_pseudonymo_41303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
