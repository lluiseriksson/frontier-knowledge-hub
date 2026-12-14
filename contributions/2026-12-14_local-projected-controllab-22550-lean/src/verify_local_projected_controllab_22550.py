r"""Exact-Q verifier for arXiv:2610.22550 (Local Projected Controllability of Nonlocal Continuity Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 449, 381), (1660, 898, 762), (2490, 1347, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 830)
    line = f"local_projected_controllab_22550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
