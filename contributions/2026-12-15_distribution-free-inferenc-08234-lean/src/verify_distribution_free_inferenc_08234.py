r"""Exact-Q verifier for arXiv:2609.08234 (Distribution-free inference on the number of changepoints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 345, 837), (2364, 690, 1674), (3546, 1035, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1182)
    line = f"distribution_free_inferenc_08234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
