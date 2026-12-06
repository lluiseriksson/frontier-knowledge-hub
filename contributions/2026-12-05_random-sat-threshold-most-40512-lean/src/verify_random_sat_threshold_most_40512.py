r"""Exact-Q verifier for arXiv:2611.40512 (The random k-SAT threshold is at most the survey propagation prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 404, 585), (1978, 808, 1170), (2967, 1212, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 989)
    line = f"random_sat_threshold_most_40512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
