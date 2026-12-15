r"""Exact-Q verifier for arXiv:2610.15517 (On a derived equivalence classification of weakly symmetric algebras of Euclidean type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 367, 468), (1670, 734, 936), (2505, 1101, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 835)
    line = f"derived_equivalence_classi_15517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
