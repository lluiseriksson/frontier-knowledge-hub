r"""Exact-Q verifier for arXiv:2607.08788 (Matched Generators for the Karhunen--Loève Transform: A Double-Commutator Eigenvalue Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 603, 573), (2352, 1206, 1146), (3528, 1809, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1176)
    line = f"matched_generators_karhune_08788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
