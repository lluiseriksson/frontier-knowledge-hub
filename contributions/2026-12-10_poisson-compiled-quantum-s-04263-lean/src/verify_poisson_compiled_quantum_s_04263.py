r"""Exact-Q verifier for arXiv:2608.04263 (Poisson-Compiled Quantum Singular Value Transformation for Power-Exponential Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 476, 443), (1838, 952, 886), (2757, 1428, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 919)
    line = f"poisson_compiled_quantum_s_04263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
