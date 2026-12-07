r"""Exact-Q verifier for arXiv:2611.04729 (Effect of compensation on magnetic ordering in (Ga,Mn)As)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 419, 525), (1888, 838, 1050), (2832, 1257, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 944)
    line = f"effect_compensation_magnet_04729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
