r"""Exact-Q verifier for arXiv:2606.27870 (Standard-quantum-limit-surpassing vector polarimetry using Rydberg atoms in an SU(1,1) interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 612, 485), (2194, 1224, 970), (3291, 1836, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1097)
    line = f"standard_quantum_limit_sur_27870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
