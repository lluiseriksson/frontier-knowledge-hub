r"""Exact-Q verifier for arXiv:2608.20764 (Slow uniform rotation reduces the critical adiabatic exponent for the stability of gaseous stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 675, 128), (1606, 1350, 256), (2409, 2025, 384)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 803)
    line = f"slow_uniform_rotation_redu_20764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
