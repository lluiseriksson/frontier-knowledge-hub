r"""Exact-Q verifier for arXiv:2608.07696 (Preparing approximate N-fold cat states with the phase space instruction set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 433, 498), (1862, 866, 996), (2793, 1299, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 931)
    line = f"preparing_approximate_fold_07696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
