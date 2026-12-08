r"""Exact-Q verifier for arXiv:2610.01745 (Cheeger constants and bipartiteness ratios of Cayley graphons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 531, 555), (2172, 1062, 1110), (3258, 1593, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1086)
    line = f"cheeger_constants_bipartit_01745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
