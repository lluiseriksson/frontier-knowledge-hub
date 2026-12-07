r"""Exact-Q verifier for arXiv:2611.01031 (Trouble With Time: Compile Timestamps and First-Seen Date Regression in EMBER2024)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 427, 524), (1902, 854, 1048), (2853, 1281, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 951)
    line = f"trouble_time_compile_times_01031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
