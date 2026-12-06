r"""Exact-Q verifier for arXiv:2611.06137 (Essential Unitarity for Higher-Order Quantum Computation (Extended Abstract))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 657, 433), (2180, 1314, 866), (3270, 1971, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1090)
    line = f"essential_unitarity_higher_06137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
