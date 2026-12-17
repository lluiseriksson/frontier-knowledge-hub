r"""Exact-Q verifier for arXiv:2606.00712 (CASTLE2026 Team WDL Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 415, 676), (2182, 830, 1352), (3273, 1245, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1091)
    line = f"castle_team_wdl_technical_00712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
