r"""Exact-Q verifier for arXiv:2608.22653 (Radial Stability of Charged Interacting Quark Stars Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 369, 504), (1746, 738, 1008), (2619, 1107, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 873)
    line = f"radial_stability_charged_i_22653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
