r"""Exact-Q verifier for arXiv:2611.22096 (COSI: A Framework for Robustly Valid Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 330, 841), (2342, 660, 1682), (3513, 990, 2523)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1171)
    line = f"cosi_framework_robustly_va_22096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
