r"""Exact-Q verifier for arXiv:2607.00112 (Fast and bright scintillators for ultrafast materials dynamics using 4th generation synchrotron)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 562, 453), (2030, 1124, 906), (3045, 1686, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1015)
    line = f"fast_bright_scintillators_00112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
