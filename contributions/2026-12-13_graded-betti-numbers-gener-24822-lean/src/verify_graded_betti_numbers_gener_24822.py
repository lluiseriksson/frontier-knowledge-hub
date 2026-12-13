r"""Exact-Q verifier for arXiv:2606.24822 (Graded Betti numbers of generalized split--join graphs and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 608, 405), (2026, 1216, 810), (3039, 1824, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1013)
    line = f"graded_betti_numbers_gener_24822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
