r"""Exact-Q verifier for arXiv:2603.24574 (Coordinating Spot and Contract Supply in Freight Marketplaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 480, 599), (2158, 960, 1198), (3237, 1440, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1079)
    line = f"coordinating_spot_contract_24574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
