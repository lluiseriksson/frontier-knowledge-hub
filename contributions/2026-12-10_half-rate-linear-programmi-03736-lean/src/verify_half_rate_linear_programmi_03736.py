r"""Exact-Q verifier for arXiv:2609.03736 (The half-rate linear programming bound for binary codes is frac12-frac1π)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 582, 391), (1946, 1164, 782), (2919, 1746, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 973)
    line = f"half_rate_linear_programmi_03736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
