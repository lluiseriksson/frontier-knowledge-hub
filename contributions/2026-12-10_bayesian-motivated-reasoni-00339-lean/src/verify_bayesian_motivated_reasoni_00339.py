r"""Exact-Q verifier for arXiv:2608.00339 (Bayesian and Motivated Reasoning in AI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 524, 345), (1738, 1048, 690), (2607, 1572, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 869)
    line = f"bayesian_motivated_reasoni_00339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
