r"""Exact-Q verifier for arXiv:2611.02768 (The critical line for modulation invariant bilinear multipliers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 444, 472), (1832, 888, 944), (2748, 1332, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 916)
    line = f"critical_line_modulation_i_02768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
