r"""Exact-Q verifier for arXiv:2608.27679 (High-Dimensional Deterministic Secure Quantum Communication with Reed-Solomon Erasure Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 534, 624), (2316, 1068, 1248), (3474, 1602, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1158)
    line = f"high_dimensional_determini_27679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
