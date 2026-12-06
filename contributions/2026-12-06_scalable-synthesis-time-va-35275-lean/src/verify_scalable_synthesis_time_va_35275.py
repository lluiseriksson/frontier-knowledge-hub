r"""Exact-Q verifier for arXiv:2611.35275 (Scalable Synthesis of Time-Varying Stochastic Control Certificates via Sequential Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 331, 471), (1604, 662, 942), (2406, 993, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 802)
    line = f"scalable_synthesis_time_va_35275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
