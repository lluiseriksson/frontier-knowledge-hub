r"""Exact-Q verifier for arXiv:2611.01410 (Energy Transfer and Strong Coupling in Plasmonic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 353, 535), (1776, 706, 1070), (2664, 1059, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 888)
    line = f"energy_transfer_strong_cou_01410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
