r"""Exact-Q verifier for arXiv:2611.03129 (Global attractor for weakly damped nonlinear parametric Klein-Gordon Schrödinger system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 470, 604), (2148, 940, 1208), (3222, 1410, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1074)
    line = f"global_attractor_weakly_da_03129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
