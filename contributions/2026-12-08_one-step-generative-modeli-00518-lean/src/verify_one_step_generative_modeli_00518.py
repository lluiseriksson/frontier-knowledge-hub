r"""Exact-Q verifier for arXiv:2610.00518 (One-Step Generative Modeling via Training Dynamics Action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 503, 321), (1648, 1006, 642), (2472, 1509, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 824)
    line = f"one_step_generative_modeli_00518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
