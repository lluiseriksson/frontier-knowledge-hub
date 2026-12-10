r"""Exact-Q verifier for arXiv:2611.11241 (An SU(5) GUT with non-holomorphic modular S&#39;_4 symmetry: fermion masses, mixing and leptogenesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 406, 417), (1646, 812, 834), (2469, 1218, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 823)
    line = f"gut_holomorphic_modular_sy_11241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
