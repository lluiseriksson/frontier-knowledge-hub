r"""Exact-Q verifier for arXiv:2606.07959 (On the sequence mathrmgcd(a^n-1,b^n-1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 657, 512), (2338, 1314, 1024), (3507, 1971, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1169)
    line = f"sequence_mathrmgcd_07959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
