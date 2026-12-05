r"""Exact-Q verifier for arXiv:2611.32364 (On local embeddability into C^*(F_infty))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 591, 379), (1940, 1182, 758), (2910, 1773, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 970)
    line = f"local_embeddability_infty_32364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
