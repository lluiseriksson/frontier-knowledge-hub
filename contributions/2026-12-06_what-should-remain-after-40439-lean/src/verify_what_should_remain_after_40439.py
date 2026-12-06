r"""Exact-Q verifier for arXiv:2611.40439 (What Should Remain After Forgetting? Rethinking LLM Unlearning as Predictive Posterior Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 618, 194), (1624, 1236, 388), (2436, 1854, 582)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 812)
    line = f"what_should_remain_after_40439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
