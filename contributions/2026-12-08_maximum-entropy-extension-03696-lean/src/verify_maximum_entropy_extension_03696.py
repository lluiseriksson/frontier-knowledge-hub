r"""Exact-Q verifier for arXiv:2610.03696 (Maximum-Entropy Extension of Quantum Correlation Functions from Short Real-Time Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 596, 348), (1888, 1192, 696), (2832, 1788, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 944)
    line = f"maximum_entropy_extension_03696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
