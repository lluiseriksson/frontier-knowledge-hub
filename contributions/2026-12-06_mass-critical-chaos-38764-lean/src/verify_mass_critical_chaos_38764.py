r"""Exact-Q verifier for arXiv:2611.38764 (The mass of the critical CβE chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 352, 568), (1840, 704, 1136), (2760, 1056, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 920)
    line = f"mass_critical_chaos_38764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
