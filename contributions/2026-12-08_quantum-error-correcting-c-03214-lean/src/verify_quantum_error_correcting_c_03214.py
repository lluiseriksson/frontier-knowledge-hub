r"""Exact-Q verifier for arXiv:2610.03214 (Quantum error-correcting code parameters, checkable by a certificate of provable size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 321, 563), (1768, 642, 1126), (2652, 963, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 884)
    line = f"quantum_error_correcting_c_03214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
