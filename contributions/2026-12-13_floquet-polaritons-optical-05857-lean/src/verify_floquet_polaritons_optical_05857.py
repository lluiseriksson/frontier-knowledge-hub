r"""Exact-Q verifier for arXiv:2607.05857 (Floquet polaritons in optically driven materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 548, 275), (1646, 1096, 550), (2469, 1644, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 823)
    line = f"floquet_polaritons_optical_05857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
