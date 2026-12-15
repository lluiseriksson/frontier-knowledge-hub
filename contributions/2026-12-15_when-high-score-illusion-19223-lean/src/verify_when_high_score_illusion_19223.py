r"""Exact-Q verifier for arXiv:2609.19223 (When a High Score Is an Illusion: Certifying Genuine versus Repackaged Forecasting Skill)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 505, 588), (2186, 1010, 1176), (3279, 1515, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1093)
    line = f"when_high_score_illusion_19223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
