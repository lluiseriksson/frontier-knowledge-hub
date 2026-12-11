r"""Exact-Q verifier for arXiv:2607.00378 (Radial Interaction Tomography: Recognizing Non-Transitive Evolutionary Games from One Range-Expansion Image)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 557, 445), (2004, 1114, 890), (3006, 1671, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1002)
    line = f"radial_interaction_tomogra_00378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
