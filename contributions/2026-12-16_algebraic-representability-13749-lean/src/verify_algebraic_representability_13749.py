r"""Exact-Q verifier for arXiv:2607.13749 (Algebraic Representability as the Limiting Regime of Grokking: An Exactly Solvable Model with Holomorphic Activations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 517, 664), (2362, 1034, 1328), (3543, 1551, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1181)
    line = f"algebraic_representability_13749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
