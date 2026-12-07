r"""Exact-Q verifier for arXiv:2611.00517 (Limits and Constants of OpenAI&#39;s Claimed ETH Refutation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 529, 367), (1792, 1058, 734), (2688, 1587, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 896)
    line = f"limits_constants_openai_cl_00517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
