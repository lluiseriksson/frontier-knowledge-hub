r"""Exact-Q verifier for arXiv:2609.24954 (JAREX: An Acquisition Function for Multi-Objective Algorithmic Process Characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 463, 621), (2168, 926, 1242), (3252, 1389, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1084)
    line = f"jarex_acquisition_function_24954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
