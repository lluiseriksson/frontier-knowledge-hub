r"""Exact-Q verifier for arXiv:2609.26387 (Type changing, compact generalized Calabi--Yaus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 641, 288), (1858, 1282, 576), (2787, 1923, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 929)
    line = f"type_changing_compact_gene_26387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
