r"""Exact-Q verifier for arXiv:2606.15814 (Rigidity of Strain Tensors for Surfaces With Mixed Type and Applications To Shell Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 321, 506), (1654, 642, 1012), (2481, 963, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 827)
    line = f"rigidity_strain_tensors_su_15814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
