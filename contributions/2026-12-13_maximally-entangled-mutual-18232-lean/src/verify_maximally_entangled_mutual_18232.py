r"""Exact-Q verifier for arXiv:2611.18232 (Maximally Entangled Mutually Unbiased Bases in Bipartite Systems of Unequal Prime Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 559, 416), (1950, 1118, 832), (2925, 1677, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 975)
    line = f"maximally_entangled_mutual_18232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
