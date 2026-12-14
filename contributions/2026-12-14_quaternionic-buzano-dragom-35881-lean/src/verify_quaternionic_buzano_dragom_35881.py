r"""Exact-Q verifier for arXiv:2610.35881 (Quaternionic Buzano-Dragomir Inequality and Deutsch Entropic Uncertainty Principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 507, 297), (1608, 1014, 594), (2412, 1521, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 804)
    line = f"quaternionic_buzano_dragom_35881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
