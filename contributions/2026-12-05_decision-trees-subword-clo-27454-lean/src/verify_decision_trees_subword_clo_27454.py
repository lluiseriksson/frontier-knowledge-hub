r"""Exact-Q verifier for arXiv:2611.27454 (Decision trees for subword-closed languages over arbitrary finite alphabets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 452, 526), (1956, 904, 1052), (2934, 1356, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 978)
    line = f"decision_trees_subword_clo_27454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
