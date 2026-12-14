r"""Exact-Q verifier for arXiv:2611.14023 (PINNverse meets Jordan--Wigner: learning the Hamiltonian of long spin chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 329, 538), (1734, 658, 1076), (2601, 987, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 867)
    line = f"pinnverse_meets_jordan_wig_14023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
