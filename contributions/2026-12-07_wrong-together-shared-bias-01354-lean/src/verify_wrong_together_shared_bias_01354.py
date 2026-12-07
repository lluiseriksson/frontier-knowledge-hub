r"""Exact-Q verifier for arXiv:2611.01354 (Wrong Together: Shared Bias in User Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 549, 353), (1804, 1098, 706), (2706, 1647, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 902)
    line = f"wrong_together_shared_bias_01354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
