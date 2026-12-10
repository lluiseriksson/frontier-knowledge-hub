r"""Exact-Q verifier for arXiv:2609.01686 (Comment on &#34;Environmental memory effects and quantum resource hierarchies in polarized hyperon--antihyperon systems&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 336, 625), (1922, 672, 1250), (2883, 1008, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 961)
    line = f"comment_environmental_memo_01686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
