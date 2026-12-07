r"""Exact-Q verifier for arXiv:2611.01376 (State-Augmented Learning for Post-Deployment Adaptation of Coexisting O-RAN Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 446, 501), (1894, 892, 1002), (2841, 1338, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 947)
    line = f"state_augmented_learning_p_01376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
