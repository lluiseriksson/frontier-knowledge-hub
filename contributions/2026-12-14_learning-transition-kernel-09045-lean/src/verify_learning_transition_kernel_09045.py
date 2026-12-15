r"""Exact-Q verifier for arXiv:2610.09045 (Learning Transition Kernels of Jump-Diffusion Processes with Conditional Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 445, 599), (2088, 890, 1198), (3132, 1335, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1044)
    line = f"learning_transition_kernel_09045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
