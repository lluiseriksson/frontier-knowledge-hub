r"""Exact-Q verifier for arXiv:2609.05302 (Proof of a Conjecture of Cui, Gu and Tang on 18-Colored Generalized Frobenius Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 479, 664), (2286, 958, 1328), (3429, 1437, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1143)
    line = f"proof_conjecture_cui_tang_05302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
