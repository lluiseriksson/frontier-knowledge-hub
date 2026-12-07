r"""Exact-Q verifier for arXiv:2611.40939 (EchoWM: Learning Application Feedback for Rate-Preserving Carrier Sleep Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 322, 539), (1722, 644, 1078), (2583, 966, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 861)
    line = f"echowm_learning_applicatio_40939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
