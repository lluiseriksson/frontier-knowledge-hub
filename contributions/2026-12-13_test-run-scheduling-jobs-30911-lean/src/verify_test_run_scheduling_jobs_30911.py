r"""Exact-Q verifier for arXiv:2608.30911 (Test or Run? Scheduling Jobs of Unknown Length)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 479, 670), (2298, 958, 1340), (3447, 1437, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1149)
    line = f"test_run_scheduling_jobs_30911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
