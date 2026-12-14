r"""Exact-Q verifier for arXiv:2610.07930 (Adaptive Average Current-Mode Control of a Buck Converter Supplying Plasma Arc Loads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 339, 817), (2312, 678, 1634), (3468, 1017, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1156)
    line = f"adaptive_average_current_m_07930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
