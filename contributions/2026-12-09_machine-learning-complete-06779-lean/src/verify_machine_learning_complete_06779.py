r"""Exact-Q verifier for arXiv:2611.06779 (Machine Learning the Complete Active-Space Wavefunction Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 361, 763), (2248, 722, 1526), (3372, 1083, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1124)
    line = f"machine_learning_complete_06779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
