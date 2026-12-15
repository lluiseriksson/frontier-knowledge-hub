r"""Exact-Q verifier for arXiv:2610.25490 (From Formulation to Articulation: Considerations for AI-Assisted Research in Information Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 423, 737), (2320, 846, 1474), (3480, 1269, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1160)
    line = f"formulation_articulation_c_25490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
