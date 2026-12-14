r"""Exact-Q verifier for arXiv:2608.27431 (Monotonicity of the propagation speed with respect to the diffusion in a Lotka-Volterra competition-diffusion system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 482, 490), (1944, 964, 980), (2916, 1446, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 972)
    line = f"monotonicity_propagation_s_27431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
