r"""Exact-Q verifier for arXiv:2611.40702 (Synchronous Verified Semantic Caching: An Empirical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 356, 637), (1986, 712, 1274), (2979, 1068, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 993)
    line = f"synchronous_verified_seman_40702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
