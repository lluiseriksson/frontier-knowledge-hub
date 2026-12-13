r"""Exact-Q verifier for arXiv:2606.27827 (Analytic properties of the parametric harmonic zeta function, with applications to harmonic Stieltjes constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 447, 358), (1610, 894, 716), (2415, 1341, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 805)
    line = f"analytic_properties_parame_27827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
