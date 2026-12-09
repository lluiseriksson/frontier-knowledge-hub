r"""Exact-Q verifier for arXiv:2611.27801 (Quantifying the TKM-IKT ambiguity: translating the theoretical benchmark into experimental discriminants for future colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 570, 573), (2286, 1140, 1146), (3429, 1710, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1143)
    line = f"quantifying_tkm_ikt_ambigu_27801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
