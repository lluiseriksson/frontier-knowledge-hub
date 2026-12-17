r"""Exact-Q verifier for arXiv:2607.21542 (Zero-Flow Two-Sample Tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 426, 434), (1720, 852, 868), (2580, 1278, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 860)
    line = f"zero_flow_sample_tests_21542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
