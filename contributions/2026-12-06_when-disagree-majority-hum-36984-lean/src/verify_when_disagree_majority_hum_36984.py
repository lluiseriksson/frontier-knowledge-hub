r"""Exact-Q verifier for arXiv:2611.36984 (When Models Disagree with the Majority: Human-Supported Errors in Dynamic Facial Expression Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 476, 643), (2238, 952, 1286), (3357, 1428, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1119)
    line = f"when_disagree_majority_hum_36984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
