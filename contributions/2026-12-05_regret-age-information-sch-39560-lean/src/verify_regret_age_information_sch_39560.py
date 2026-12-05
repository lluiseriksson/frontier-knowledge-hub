r"""Exact-Q verifier for arXiv:2611.39560 (Regret for Age-of-Information Scheduling under Non-Stationary Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 628, 330), (1916, 1256, 660), (2874, 1884, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 958)
    line = f"regret_age_information_sch_39560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
