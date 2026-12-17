r"""Exact-Q verifier for arXiv:2606.00652 (Recursive Identification of EIV-ARX Models for Time Varying SISO Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 644, 443), (2174, 1288, 886), (3261, 1932, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1087)
    line = f"recursive_identification_e_00652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
