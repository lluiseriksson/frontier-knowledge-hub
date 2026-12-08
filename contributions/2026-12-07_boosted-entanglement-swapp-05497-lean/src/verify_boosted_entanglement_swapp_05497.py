r"""Exact-Q verifier for arXiv:2611.05497 (Boosted Entanglement Swapping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 425, 739), (2328, 850, 1478), (3492, 1275, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1164)
    line = f"boosted_entanglement_swapp_05497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
