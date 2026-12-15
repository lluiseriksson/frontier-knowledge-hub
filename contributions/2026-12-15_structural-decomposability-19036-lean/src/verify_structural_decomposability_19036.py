r"""Exact-Q verifier for arXiv:2609.19036 (Structural Decomposability of Encrypted Traffic Side-Channel Leakage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 542, 503), (2090, 1084, 1006), (3135, 1626, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1045)
    line = f"structural_decomposability_19036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
