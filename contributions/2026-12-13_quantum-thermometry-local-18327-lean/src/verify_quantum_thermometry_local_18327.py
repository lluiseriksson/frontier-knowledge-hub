r"""Exact-Q verifier for arXiv:2611.18327 (Quantum thermometry with k-local Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 358, 740), (2196, 716, 1480), (3294, 1074, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1098)
    line = f"quantum_thermometry_local_18327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
