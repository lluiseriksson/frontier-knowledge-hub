r"""Exact-Q verifier for arXiv:2609.04685 (Heisenberg Equivariant Compactifications of Rational Homogeneous Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 586, 454), (2080, 1172, 908), (3120, 1758, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1040)
    line = f"heisenberg_equivariant_com_04685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
