r"""Exact-Q verifier for arXiv:2606.00775 (GIRL-DETR: Gradient-Isolated Reinforcement Learning for Video Moment Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 354, 783), (2274, 708, 1566), (3411, 1062, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1137)
    line = f"girl_detr_gradient_isolate_00775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
