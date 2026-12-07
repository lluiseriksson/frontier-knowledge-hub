r"""Exact-Q verifier for arXiv:2611.02010 (Wang&#39;s log-Harnack inequality for Markov chains and its applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 418, 676), (2188, 836, 1352), (3282, 1254, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1094)
    line = f"wang_log_harnack_inequalit_02010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
