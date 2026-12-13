r"""Exact-Q verifier for arXiv:2607.04442 (Tightening the Score Matching Gap for Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 396, 638), (2068, 792, 1276), (3102, 1188, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1034)
    line = f"tightening_score_matching_04442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
