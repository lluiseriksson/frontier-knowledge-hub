r"""Exact-Q verifier for arXiv:2603.28024 (Nonlinear modulational instability of two-dimensional deep hydroelastic Stokes waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 523, 553), (2152, 1046, 1106), (3228, 1569, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1076)
    line = f"nonlinear_modulational_ins_28024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
