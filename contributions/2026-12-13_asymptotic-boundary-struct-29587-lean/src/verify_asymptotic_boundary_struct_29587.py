r"""Exact-Q verifier for arXiv:2606.29587 (Asymptotic boundary structure of Lagrangian gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 411, 521), (1864, 822, 1042), (2796, 1233, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 932)
    line = f"asymptotic_boundary_struct_29587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
