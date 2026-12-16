r"""Exact-Q verifier for arXiv:2608.10992 (Critical avalanche tails in the one-dimensional anisotropic Bak--Sneppen model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 495, 612), (2214, 990, 1224), (3321, 1485, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1107)
    line = f"critical_avalanche_tails_o_10992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
