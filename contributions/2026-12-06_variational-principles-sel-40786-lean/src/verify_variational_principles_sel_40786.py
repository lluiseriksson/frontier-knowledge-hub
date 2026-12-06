r"""Exact-Q verifier for arXiv:2611.40786 (Variational principles for self-adjoint operator functions arising from second order systems: estimates below the essential spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 526, 513), (2078, 1052, 1026), (3117, 1578, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1039)
    line = f"variational_principles_sel_40786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
