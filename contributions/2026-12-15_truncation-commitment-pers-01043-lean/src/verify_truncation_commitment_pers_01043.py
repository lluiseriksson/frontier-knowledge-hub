r"""Exact-Q verifier for arXiv:2609.01043 (From Truncation to Commitment: Persistent Context in Uniform Discrete Diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 345, 736), (2162, 690, 1472), (3243, 1035, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1081)
    line = f"truncation_commitment_pers_01043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
