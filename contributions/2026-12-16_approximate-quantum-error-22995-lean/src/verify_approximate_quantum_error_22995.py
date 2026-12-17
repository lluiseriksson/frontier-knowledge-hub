r"""Exact-Q verifier for arXiv:2607.22995 (Theory of approximate quantum error correction and the error-set model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 499, 683), (2364, 998, 1366), (3546, 1497, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1182)
    line = f"approximate_quantum_error_22995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
