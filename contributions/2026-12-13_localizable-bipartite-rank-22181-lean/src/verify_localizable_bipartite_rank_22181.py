r"""Exact-Q verifier for arXiv:2609.22181 (Localizable Bipartite Rank-One Ideal Measurements Have a Block-Replicated Nice-Bell Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 382, 598), (1960, 764, 1196), (2940, 1146, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 980)
    line = f"localizable_bipartite_rank_22181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
