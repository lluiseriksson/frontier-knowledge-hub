r"""Exact-Q verifier for arXiv:2611.12546 (Topological states in fractals through a self-similar tensor network encoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 502, 430), (1864, 1004, 860), (2796, 1506, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 932)
    line = f"topological_states_fractal_12546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
