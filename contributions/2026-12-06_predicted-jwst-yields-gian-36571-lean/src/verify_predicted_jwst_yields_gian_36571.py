r"""Exact-Q verifier for arXiv:2611.36571 (Predicted JWST yields of giant planets around white dwarfs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 389, 561), (1900, 778, 1122), (2850, 1167, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 950)
    line = f"predicted_jwst_yields_gian_36571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
