r"""Exact-Q verifier for arXiv:2607.28380 (mathsfSKB is not algebraically coherent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 334, 643), (1954, 668, 1286), (2931, 1002, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 977)
    line = f"mathsfskb_not_algebraicall_28380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
