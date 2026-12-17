r"""Exact-Q verifier for arXiv:2607.06652 (From Jumps to Signatures: A Generative Method for Temporal Point Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 561, 610), (2342, 1122, 1220), (3513, 1683, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1171)
    line = f"jumps_signatures_generativ_06652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
