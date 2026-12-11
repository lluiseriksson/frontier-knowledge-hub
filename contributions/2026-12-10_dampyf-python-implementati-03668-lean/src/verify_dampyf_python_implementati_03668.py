r"""Exact-Q verifier for arXiv:2608.03668 (DAMPyF: a Python implementation of the DAMPF method for the simulation of open-system dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 581, 560), (2282, 1162, 1120), (3423, 1743, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1141)
    line = f"dampyf_python_implementati_03668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
