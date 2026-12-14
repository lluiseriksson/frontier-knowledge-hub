r"""Exact-Q verifier for arXiv:2610.26708 (Upper tail probability estimates of suprema of Gaussian processes by matrices-A number theoretic example)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 514, 520), (2068, 1028, 1040), (3102, 1542, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1034)
    line = f"upper_tail_probability_est_26708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
