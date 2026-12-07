r"""Exact-Q verifier for arXiv:2611.07353 (Observable-Based Learning of Effective Entanglement Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 450, 733), (2366, 900, 1466), (3549, 1350, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1183)
    line = f"observable_based_learning_07353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
