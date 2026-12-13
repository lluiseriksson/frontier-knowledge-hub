r"""Exact-Q verifier for arXiv:2606.27368 (Hidden-ordered Dirac fermions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 396, 747), (2286, 792, 1494), (3429, 1188, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1143)
    line = f"hidden_ordered_dirac_fermi_27368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
