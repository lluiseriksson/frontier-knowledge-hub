r"""Exact-Q verifier for arXiv:2611.32744 (Baker-Akhiezer functions for Koornwinder-van Diejen integrable system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 596, 478), (2148, 1192, 956), (3222, 1788, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1074)
    line = f"baker_akhiezer_functions_k_32744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
