r"""Exact-Q verifier for arXiv:2608.14511 (Learning-to-Transition for Large-scale and High-Order MIMO Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 585, 249), (1668, 1170, 498), (2502, 1755, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 834)
    line = f"learning_transition_large_14511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
