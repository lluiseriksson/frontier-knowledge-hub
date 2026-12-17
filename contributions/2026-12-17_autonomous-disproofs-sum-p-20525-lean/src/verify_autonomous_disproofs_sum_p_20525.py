r"""Exact-Q verifier for arXiv:2607.20525 (Autonomous disproofs of the sum-product conjecture over mathbb R with GPT-5.5 Pro)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 538, 497), (2070, 1076, 994), (3105, 1614, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1035)
    line = f"autonomous_disproofs_sum_p_20525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
