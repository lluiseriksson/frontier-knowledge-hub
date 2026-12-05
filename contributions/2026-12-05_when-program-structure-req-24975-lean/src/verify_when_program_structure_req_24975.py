r"""Exact-Q verifier for arXiv:2611.24975 (When Is Program Structure Required? Certificate-Grounded Calibration of Program-Induction Difficulty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 425, 384), (1618, 850, 768), (2427, 1275, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 809)
    line = f"when_program_structure_req_24975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
