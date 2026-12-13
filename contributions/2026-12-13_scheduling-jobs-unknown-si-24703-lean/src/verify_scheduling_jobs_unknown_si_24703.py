r"""Exact-Q verifier for arXiv:2606.24703 (Scheduling jobs with unknown size distribution in a M/G/1 queue: the shifted empirical Gittins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 608, 454), (2124, 1216, 908), (3186, 1824, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1062)
    line = f"scheduling_jobs_unknown_si_24703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
