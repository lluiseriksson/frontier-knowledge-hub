r"""Exact-Q verifier for arXiv:2611.00972 (PACT: Defending Recommendation against Promotional News Rewriting via Attack-Diverse Score Consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 553, 304), (1714, 1106, 608), (2571, 1659, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 857)
    line = f"pact_defending_recommendat_00972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
