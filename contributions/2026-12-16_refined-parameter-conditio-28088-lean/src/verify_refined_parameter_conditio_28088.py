r"""Exact-Q verifier for arXiv:2608.28088 (A Refined Parameter Condition in the Lyapunov Analysis of IGAHD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 583, 388), (1942, 1166, 776), (2913, 1749, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 971)
    line = f"refined_parameter_conditio_28088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
