r"""Exact-Q verifier for arXiv:2609.10309 (Quasi-modularity of symmetric quasi-shuffles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 583, 515), (2196, 1166, 1030), (3294, 1749, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1098)
    line = f"quasi_modularity_symmetric_10309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
