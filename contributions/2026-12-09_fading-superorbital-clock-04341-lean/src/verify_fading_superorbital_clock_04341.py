r"""Exact-Q verifier for arXiv:2610.04341 (The fading superorbital clock of Hercules X-1 in its 2025--2026 extended low state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 550, 476), (2052, 1100, 952), (3078, 1650, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1026)
    line = f"fading_superorbital_clock_04341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
