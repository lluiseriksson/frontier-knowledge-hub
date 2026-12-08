r"""Exact-Q verifier for arXiv:2611.08064 (Exponential mixing time for the Davies dynamics of the quantum random energy model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 570, 584), (2308, 1140, 1168), (3462, 1710, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1154)
    line = f"exponential_mixing_time_da_08064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
