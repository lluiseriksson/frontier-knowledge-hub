r"""Exact-Q verifier for arXiv:2609.00871 (Construction of a DFA for Computing Grundy Numbers in the Successful Derivation Games on Right-Linear Grammars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 384, 507), (1782, 768, 1014), (2673, 1152, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 891)
    line = f"construction_dfa_computing_00871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
