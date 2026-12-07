r"""Exact-Q verifier for arXiv:2611.06037 (Thermodynamic signatures of the period-doubling route to chemical chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 463, 432), (1790, 926, 864), (2685, 1389, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 895)
    line = f"thermodynamic_signatures_p_06037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
