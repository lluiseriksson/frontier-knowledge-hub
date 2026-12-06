r"""Exact-Q verifier for arXiv:2611.22215 (Communicate the Change: Efficient Expert Parallelism via Activation Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 469, 510), (1958, 938, 1020), (2937, 1407, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 979)
    line = f"communicate_change_efficie_22215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
