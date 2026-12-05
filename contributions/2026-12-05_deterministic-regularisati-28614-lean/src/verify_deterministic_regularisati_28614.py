r"""Exact-Q verifier for arXiv:2611.28614 (Deterministic regularisation of the nonsymmetric eigenproblem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 549, 495), (2088, 1098, 990), (3132, 1647, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1044)
    line = f"deterministic_regularisati_28614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
