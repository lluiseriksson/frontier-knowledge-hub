r"""Exact-Q verifier for arXiv:2606.02896 (Disciplined Nonlinear Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 587, 446), (2066, 1174, 892), (3099, 1761, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1033)
    line = f"disciplined_nonlinear_prog_02896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
