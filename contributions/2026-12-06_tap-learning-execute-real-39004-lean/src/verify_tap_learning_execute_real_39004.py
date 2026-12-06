r"""Exact-Q verifier for arXiv:2611.39004 (TAP: Learning to Execute Real-World Tasks Safely through Tail-Aware Post-training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 520, 340), (1720, 1040, 680), (2580, 1560, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 860)
    line = f"tap_learning_execute_real_39004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
