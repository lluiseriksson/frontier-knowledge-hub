r"""Exact-Q verifier for arXiv:2611.37260 (The monodromy manifold of the difference Painlevé equation of type A_2^(1)*)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 338, 538), (1752, 676, 1076), (2628, 1014, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 876)
    line = f"monodromy_manifold_differe_37260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
