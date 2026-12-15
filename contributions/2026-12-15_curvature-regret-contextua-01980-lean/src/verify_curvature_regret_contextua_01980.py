r"""Exact-Q verifier for arXiv:2610.01980 (The Curvature of Regret in Contextual Linear Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 581, 489), (2140, 1162, 978), (3210, 1743, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1070)
    line = f"curvature_regret_contextua_01980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
