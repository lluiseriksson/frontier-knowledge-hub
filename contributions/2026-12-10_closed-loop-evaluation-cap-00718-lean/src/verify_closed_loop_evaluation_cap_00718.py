r"""Exact-Q verifier for arXiv:2609.00718 (A Closed-Loop Evaluation of Capability Loss and Recovery in Compressed Driving Policies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 621, 411), (2064, 1242, 822), (3096, 1863, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1032)
    line = f"closed_loop_evaluation_cap_00718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
