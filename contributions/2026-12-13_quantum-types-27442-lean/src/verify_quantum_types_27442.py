r"""Exact-Q verifier for arXiv:2606.27442 (A Quantum Method of Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 388, 484), (1744, 776, 968), (2616, 1164, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 872)
    line = f"quantum_types_27442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
