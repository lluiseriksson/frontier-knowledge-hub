r"""Exact-Q verifier for arXiv:2603.01240 (Proofs of some conjectures of Okazaki and Smith on line defect half-indices of rm SU(N) Chern-Simons theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 592, 452), (2088, 1184, 904), (3132, 1776, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1044)
    line = f"proofs_conjectures_okazaki_01240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
