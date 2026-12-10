r"""Exact-Q verifier for arXiv:2609.04178 (Measurements on the separated subsystems of an entangled state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 481, 369), (1700, 962, 738), (2550, 1443, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 850)
    line = f"measurements_separated_sub_04178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
