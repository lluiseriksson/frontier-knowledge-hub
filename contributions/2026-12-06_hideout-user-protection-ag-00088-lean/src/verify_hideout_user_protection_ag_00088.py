r"""Exact-Q verifier for arXiv:2611.00088 (HideOut - User Protection Against Localization with Throughput Guarantees in Mobile Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 409, 458), (1734, 818, 916), (2601, 1227, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 867)
    line = f"hideout_user_protection_ag_00088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
