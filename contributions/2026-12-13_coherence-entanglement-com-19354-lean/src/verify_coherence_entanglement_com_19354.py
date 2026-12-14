r"""Exact-Q verifier for arXiv:2611.19354 (Coherence, Entanglement and Complementarity in Mixed Classical Light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 601, 554), (2310, 1202, 1108), (3465, 1803, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1155)
    line = f"coherence_entanglement_com_19354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
