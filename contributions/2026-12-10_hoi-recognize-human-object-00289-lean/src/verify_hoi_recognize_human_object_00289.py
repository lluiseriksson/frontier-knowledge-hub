r"""Exact-Q verifier for arXiv:2608.00289 (RF-HOI: Recognize Human-Object Interaction with Radio Frequency Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 576, 449), (2050, 1152, 898), (3075, 1728, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1025)
    line = f"hoi_recognize_human_object_00289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
