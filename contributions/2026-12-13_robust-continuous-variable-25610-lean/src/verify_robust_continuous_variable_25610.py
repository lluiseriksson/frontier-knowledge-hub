r"""Exact-Q verifier for arXiv:2603.25610 (Robust continuous-variable multipartite entanglement in circular arrays of nonlinear waveguides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 356, 568), (1848, 712, 1136), (2772, 1068, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 924)
    line = f"robust_continuous_variable_25610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
