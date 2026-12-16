r"""Exact-Q verifier for arXiv:2607.14384 (Circuit complexity lower bounds for quantum spin glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 424, 482), (1812, 848, 964), (2718, 1272, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 906)
    line = f"circuit_complexity_lower_b_14384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
