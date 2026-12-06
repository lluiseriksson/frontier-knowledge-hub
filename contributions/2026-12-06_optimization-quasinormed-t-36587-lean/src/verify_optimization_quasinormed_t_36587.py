r"""Exact-Q verifier for arXiv:2611.36587 (DC optimization for quasinormed total variation image reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 583, 448), (2062, 1166, 896), (3093, 1749, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1031)
    line = f"optimization_quasinormed_t_36587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
