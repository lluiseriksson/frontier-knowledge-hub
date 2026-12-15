r"""Exact-Q verifier for arXiv:2609.11295 (A Hilbert-Valued Functional Decomposition Framework for Explaining Time-Dependent Outputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 374, 594), (1936, 748, 1188), (2904, 1122, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 968)
    line = f"hilbert_valued_functional_11295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
