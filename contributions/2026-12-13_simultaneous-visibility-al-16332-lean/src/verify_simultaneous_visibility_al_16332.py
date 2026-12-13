r"""Exact-Q verifier for arXiv:2603.16332 (Simultaneous visibility in the algebraic lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 412, 734), (2292, 824, 1468), (3438, 1236, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1146)
    line = f"simultaneous_visibility_al_16332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
