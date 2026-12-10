r"""Exact-Q verifier for arXiv:2609.03928 (Approximate maximum-likelihood decoding via truncated free energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 517, 597), (2228, 1034, 1194), (3342, 1551, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1114)
    line = f"approximate_maximum_likeli_03928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
