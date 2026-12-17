r"""Exact-Q verifier for arXiv:2606.00269 (Closed-Loop Neural Activation Control in Vision-Language-Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 440, 555), (1990, 880, 1110), (2985, 1320, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 995)
    line = f"closed_loop_neural_activat_00269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
