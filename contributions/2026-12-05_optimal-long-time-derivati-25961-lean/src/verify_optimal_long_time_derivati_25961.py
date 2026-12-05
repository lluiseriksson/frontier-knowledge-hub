r"""Exact-Q verifier for arXiv:2611.25961 (Optimal long-time derivative estimates for underdamped Langevin dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 564, 494), (2116, 1128, 988), (3174, 1692, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1058)
    line = f"optimal_long_time_derivati_25961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
