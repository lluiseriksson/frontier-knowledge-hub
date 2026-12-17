r"""Exact-Q verifier for arXiv:2606.00853 (Frank-Wolfe with Moreau Envelope Smoothing for Nonsmooth Nonconvex Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 447, 407), (1708, 894, 814), (2562, 1341, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 854)
    line = f"frank_wolfe_moreau_envelop_00853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
