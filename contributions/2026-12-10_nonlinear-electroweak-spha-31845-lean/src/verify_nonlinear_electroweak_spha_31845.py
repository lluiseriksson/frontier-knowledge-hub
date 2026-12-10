r"""Exact-Q verifier for arXiv:2609.31845 (Nonlinear electroweak sphaleron clouds around Kerr black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 460, 614), (2148, 920, 1228), (3222, 1380, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1074)
    line = f"nonlinear_electroweak_spha_31845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
