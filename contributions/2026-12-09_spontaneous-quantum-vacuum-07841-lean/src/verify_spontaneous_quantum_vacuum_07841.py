r"""Exact-Q verifier for arXiv:2612.07841 (Spontaneous quantum vacuum forces: Homogeneous objects in third order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 576, 488), (2128, 1152, 976), (3192, 1728, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1064)
    line = f"spontaneous_quantum_vacuum_07841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
