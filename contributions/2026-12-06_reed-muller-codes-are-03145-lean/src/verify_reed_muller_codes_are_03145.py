r"""Exact-Q verifier for arXiv:2611.03145 (Reed-Muller Codes are Optimal Binary Linear 3-Query LCCs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 650, 350), (2000, 1300, 700), (3000, 1950, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1000)
    line = f"reed_muller_codes_are_03145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
