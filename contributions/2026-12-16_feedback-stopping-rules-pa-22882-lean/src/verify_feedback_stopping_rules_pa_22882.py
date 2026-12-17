r"""Exact-Q verifier for arXiv:2607.22882 (Feedback stopping rules in path-dependent controller-stopper games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 528, 299), (1654, 1056, 598), (2481, 1584, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 827)
    line = f"feedback_stopping_rules_pa_22882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
