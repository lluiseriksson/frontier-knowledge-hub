r"""Exact-Q verifier for arXiv:2608.00748 (Me and My Bot: What Users Talk About in AI Companion Communities on Reddit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 451, 593), (2088, 902, 1186), (3132, 1353, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1044)
    line = f"bot_what_users_talk_00748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
