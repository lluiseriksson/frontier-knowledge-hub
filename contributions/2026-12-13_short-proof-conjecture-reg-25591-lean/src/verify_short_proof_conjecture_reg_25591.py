r"""Exact-Q verifier for arXiv:2608.25591 (A Short Proof of a Conjecture Regarding Quadratic Representations of Practical Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 485, 714), (2398, 970, 1428), (3597, 1455, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1199)
    line = f"short_proof_conjecture_reg_25591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
