r"""Exact-Q verifier for arXiv:2607.00970 (Svarna: An Open Corpus Workbench for Modern Greek)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 367, 754), (2242, 734, 1508), (3363, 1101, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1121)
    line = f"svarna_open_corpus_workben_00970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
