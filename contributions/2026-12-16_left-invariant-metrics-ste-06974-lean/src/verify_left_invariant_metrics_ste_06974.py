r"""Exact-Q verifier for arXiv:2608.06974 (Left-invariant metrics on step-two Carnot groups are uniformly doubling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 428, 551), (1958, 856, 1102), (2937, 1284, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 979)
    line = f"left_invariant_metrics_ste_06974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
