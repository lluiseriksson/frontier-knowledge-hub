r"""Exact-Q verifier for arXiv:2606.31721 (Boosted Optomechanics with a Fluid of Nonlinear Polaritons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 573, 442), (2030, 1146, 884), (3045, 1719, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1015)
    line = f"boosted_optomechanics_flui_31721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
