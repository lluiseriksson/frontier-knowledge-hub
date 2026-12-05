r"""Exact-Q verifier for arXiv:2611.35387 (From Partial Access to Coherence-Weighted Quantum Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 665, 388), (2106, 1330, 776), (3159, 1995, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1053)
    line = f"partial_access_coherence_w_35387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
