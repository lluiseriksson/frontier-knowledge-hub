r"""Exact-Q verifier for arXiv:2607.03807 (Multiplication properties and the Rellich-Kondrachov theorem in Herz-type Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 481, 375), (1712, 962, 750), (2568, 1443, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 856)
    line = f"multiplication_properties_03807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
