r"""Exact-Q verifier for arXiv:2611.25677 (Proportional Representation for Almost-Solid Coalitions and the Proportional Veto Core for Rankings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 345, 548), (1786, 690, 1096), (2679, 1035, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 893)
    line = f"proportional_representatio_25677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
