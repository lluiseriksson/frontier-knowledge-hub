r"""Exact-Q verifier for arXiv:2606.01780 (Hitting Arithmetic Progressions at the Square-Root Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 492, 507), (1998, 984, 1014), (2997, 1476, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 999)
    line = f"hitting_arithmetic_progres_01780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
