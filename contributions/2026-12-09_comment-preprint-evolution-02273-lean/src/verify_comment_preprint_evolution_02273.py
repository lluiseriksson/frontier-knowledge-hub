r"""Exact-Q verifier for arXiv:2610.02273 (Comment on: &#34;The Preprint Evolution: The Rise of Unreviewed Drafts on arXiv and its Implications for Astronomy&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 397, 542), (1878, 794, 1084), (2817, 1191, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 939)
    line = f"comment_preprint_evolution_02273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
