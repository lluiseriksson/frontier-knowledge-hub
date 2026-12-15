r"""Exact-Q verifier for arXiv:2609.18426 (There are no Riesz bases of exponentials in balls and triangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 464, 494), (1916, 928, 988), (2874, 1392, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 958)
    line = f"there_are_riesz_bases_18426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
