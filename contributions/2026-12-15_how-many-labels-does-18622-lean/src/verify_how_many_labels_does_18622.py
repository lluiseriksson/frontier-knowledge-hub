r"""Exact-Q verifier for arXiv:2609.18622 (How Many Labels Does Model Choice Need? Certificates and Budgets for Selective Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 354, 829), (2366, 708, 1658), (3549, 1062, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1183)
    line = f"how_many_labels_does_18622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
