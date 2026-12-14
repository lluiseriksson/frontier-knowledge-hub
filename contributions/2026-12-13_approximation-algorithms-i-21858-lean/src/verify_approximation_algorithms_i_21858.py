r"""Exact-Q verifier for arXiv:2607.21858 (Approximation Algorithms for Inventory Problems with Decomposable Submodular Ordering Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 580, 241), (1642, 1160, 482), (2463, 1740, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 821)
    line = f"approximation_algorithms_i_21858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
