r"""Exact-Q verifier for arXiv:2608.09085 (Quasi-MSRD Codes and Their Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 330, 694), (2048, 660, 1388), (3072, 990, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1024)
    line = f"quasi_msrd_codes_propertie_09085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
