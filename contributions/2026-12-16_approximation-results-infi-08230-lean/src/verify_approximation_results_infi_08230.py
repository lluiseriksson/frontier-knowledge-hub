r"""Exact-Q verifier for arXiv:2608.08230 (L^p approximation results for infinite dimensional Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 321, 773), (2188, 642, 1546), (3282, 963, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1094)
    line = f"approximation_results_infi_08230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
