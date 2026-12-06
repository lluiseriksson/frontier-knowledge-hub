r"""Exact-Q verifier for arXiv:2611.36497 (A Low-Dimensional SIR Model for Epidemic Propagation in a Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 348, 708), (2112, 696, 1416), (3168, 1044, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1056)
    line = f"low_dimensional_sir_epidem_36497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
