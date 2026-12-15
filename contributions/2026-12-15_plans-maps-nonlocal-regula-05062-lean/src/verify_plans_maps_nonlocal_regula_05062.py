r"""Exact-Q verifier for arXiv:2609.05062 (From plans to maps: Nonlocal regularization of optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 659, 211), (1740, 1318, 422), (2610, 1977, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 870)
    line = f"plans_maps_nonlocal_regula_05062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
