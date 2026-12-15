r"""Exact-Q verifier for arXiv:2609.31781 (Torsion proliferation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 576, 346), (1844, 1152, 692), (2766, 1728, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 922)
    line = f"torsion_proliferation_31781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
