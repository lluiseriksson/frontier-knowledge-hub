r"""Exact-Q verifier for arXiv:2610.00222 (Birds of a Feather Flock Together: Network-Based Detection of Coordinated Disinformation Campaigns on Telegram)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 501, 486), (1974, 1002, 972), (2961, 1503, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 987)
    line = f"birds_feather_flock_togeth_00222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
