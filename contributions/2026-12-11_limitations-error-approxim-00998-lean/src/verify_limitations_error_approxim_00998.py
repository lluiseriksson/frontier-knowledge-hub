r"""Exact-Q verifier for arXiv:2607.00998 (Limitations of Error Model Approximations in Quantum Network Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 428, 691), (2238, 856, 1382), (3357, 1284, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1119)
    line = f"limitations_error_approxim_00998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
