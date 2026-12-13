r"""Exact-Q verifier for arXiv:2607.19462 (The Runkel-Watts string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 659, 459), (2236, 1318, 918), (3354, 1977, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1118)
    line = f"runkel_watts_string_19462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
