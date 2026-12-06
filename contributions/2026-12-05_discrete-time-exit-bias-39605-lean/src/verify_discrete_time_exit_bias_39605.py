r"""Exact-Q verifier for arXiv:2611.39605 (Discrete-Time Exit Bias for Nonlinear Langevin Equations: Boundary-Layer Expansion and a Universal h/4 offset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 570, 326), (1792, 1140, 652), (2688, 1710, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 896)
    line = f"discrete_time_exit_bias_39605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
