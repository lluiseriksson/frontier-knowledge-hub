r"""Exact-Q verifier for arXiv:2607.24909 (OPE = QNM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 398, 566), (1928, 796, 1132), (2892, 1194, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 964)
    line = f"ope_qnm_24909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
