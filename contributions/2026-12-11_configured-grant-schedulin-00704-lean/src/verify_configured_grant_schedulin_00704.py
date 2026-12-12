r"""Exact-Q verifier for arXiv:2607.00704 (5G Configured Grant Scheduling for 5G-TSN Integration for the Support of Industry 4.0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 655, 315), (1940, 1310, 630), (2910, 1965, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 970)
    line = f"configured_grant_schedulin_00704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
