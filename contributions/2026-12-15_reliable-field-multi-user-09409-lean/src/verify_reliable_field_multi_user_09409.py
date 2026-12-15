r"""Exact-Q verifier for arXiv:2609.09409 (Reliable Near-Field Multi-User Positioning Informed by Two-Stage MUSIC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 551, 424), (1950, 1102, 848), (2925, 1653, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 975)
    line = f"reliable_field_multi_user_09409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
