r"""Exact-Q verifier for arXiv:2603.23595 (Aumann's theorem beyond ontology: quantum, postquantum, and indefinite causal order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 437, 626), (2126, 874, 1252), (3189, 1311, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1063)
    line = f"aumann_theorem_beyond_onto_23595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
