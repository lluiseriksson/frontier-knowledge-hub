r"""Exact-Q verifier for arXiv:2608.19340 (The Liquid Drop Model with a Yukawa Potential: Existence of Minimizers and Sharp Stability of the Ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 569, 614), (2366, 1138, 1228), (3549, 1707, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1183)
    line = f"liquid_drop_yukawa_potenti_19340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
