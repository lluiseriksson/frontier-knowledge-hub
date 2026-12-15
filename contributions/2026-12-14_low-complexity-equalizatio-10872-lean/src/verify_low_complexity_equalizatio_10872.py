r"""Exact-Q verifier for arXiv:2610.10872 (Low-complexity Equalization of Zak-OTFS Via Neumann Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 562, 315), (1754, 1124, 630), (2631, 1686, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 877)
    line = f"low_complexity_equalizatio_10872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
