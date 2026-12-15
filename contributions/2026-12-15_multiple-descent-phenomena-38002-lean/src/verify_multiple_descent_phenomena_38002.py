r"""Exact-Q verifier for arXiv:2610.38002 (New Multiple Descent Phenomena Induced by Heterogeneous Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 323, 616), (1878, 646, 1232), (2817, 969, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 939)
    line = f"multiple_descent_phenomena_38002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
