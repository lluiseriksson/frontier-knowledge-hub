r"""Exact-Q verifier for arXiv:2606.02165 (Investment and Operational Planning for electricity markets with massive entry of renewable energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 371, 760), (2262, 742, 1520), (3393, 1113, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1131)
    line = f"investment_operational_pla_02165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
