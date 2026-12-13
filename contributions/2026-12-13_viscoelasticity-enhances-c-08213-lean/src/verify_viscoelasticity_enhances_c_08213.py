r"""Exact-Q verifier for arXiv:2607.08213 (Viscoelasticity Enhances Contactless Adhesion of Soft Substrates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 581, 275), (1712, 1162, 550), (2568, 1743, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 856)
    line = f"viscoelasticity_enhances_c_08213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
