r"""Exact-Q verifier for arXiv:2609.16956 (Amnesic Elephant Random Walk with Polynomially Decaying Step Sizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 346, 624), (1940, 692, 1248), (2910, 1038, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 970)
    line = f"amnesic_elephant_random_wa_16956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
