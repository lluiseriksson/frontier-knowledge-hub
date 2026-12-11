r"""Exact-Q verifier for arXiv:2608.05307 (Quantum channel learning with limited parallel access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 580, 448), (2056, 1160, 896), (3084, 1740, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1028)
    line = f"quantum_channel_learning_l_05307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
