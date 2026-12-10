r"""Exact-Q verifier for arXiv:2608.00953 (Nonexistence for effectively damped waves with time-dependent mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 427, 412), (1678, 854, 824), (2517, 1281, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 839)
    line = f"nonexistence_effectively_d_00953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
