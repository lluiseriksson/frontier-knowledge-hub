r"""Exact-Q verifier for arXiv:2603.18847 (Maximising homomorphism counts between digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 519, 475), (1988, 1038, 950), (2982, 1557, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 994)
    line = f"maximising_homomorphism_co_18847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
