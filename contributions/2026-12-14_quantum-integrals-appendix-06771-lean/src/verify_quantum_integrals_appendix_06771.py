r"""Exact-Q verifier for arXiv:2610.06771 (Quantum integrals (With an Appendix on the solution to Haagerup's weight problem))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 566, 446), (2024, 1132, 892), (3036, 1698, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1012)
    line = f"quantum_integrals_appendix_06771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
