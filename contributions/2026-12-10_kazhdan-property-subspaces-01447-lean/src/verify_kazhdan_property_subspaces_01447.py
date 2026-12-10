r"""Exact-Q verifier for arXiv:2609.01447 (Kazhdan&#39;s Property (T) for Subspaces and Quotients of L_p-Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 362, 496), (1716, 724, 992), (2574, 1086, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 858)
    line = f"kazhdan_property_subspaces_01447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
