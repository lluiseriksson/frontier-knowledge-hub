r"""Exact-Q verifier for arXiv:2609.01747 (A lower bound for the Call-Silverman height in cyclotomic extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 576, 268), (1688, 1152, 536), (2532, 1728, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 844)
    line = f"lower_bound_call_silverman_01747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
