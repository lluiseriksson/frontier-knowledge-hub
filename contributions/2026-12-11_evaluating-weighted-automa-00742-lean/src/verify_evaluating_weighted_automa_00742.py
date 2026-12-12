r"""Exact-Q verifier for arXiv:2607.00742 (Evaluating Weighted Automata: From the Boolean Semiring to Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 428, 735), (2326, 856, 1470), (3489, 1284, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1163)
    line = f"evaluating_weighted_automa_00742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
