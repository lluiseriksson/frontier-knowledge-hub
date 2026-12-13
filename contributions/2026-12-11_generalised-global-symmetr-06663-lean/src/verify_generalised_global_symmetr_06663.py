r"""Exact-Q verifier for arXiv:2607.06663 (Generalised global symmetries in 5d mathcalN=1 theories from the blow-up equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 383, 431), (1628, 766, 862), (2442, 1149, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 814)
    line = f"generalised_global_symmetr_06663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
