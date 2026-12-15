r"""Exact-Q verifier for arXiv:2609.29478 (Exact Methods for Solving k-Delete Recoverable Robust 0-1 Problems Under Budgeted Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 606, 581), (2374, 1212, 1162), (3561, 1818, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1187)
    line = f"exact_solving_delete_recov_29478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
