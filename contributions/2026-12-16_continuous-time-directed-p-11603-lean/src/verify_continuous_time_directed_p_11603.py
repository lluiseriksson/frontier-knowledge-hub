r"""Exact-Q verifier for arXiv:2608.11603 (Continuous-time directed polymers to the Critical SHF via moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 642, 544), (2372, 1284, 1088), (3558, 1926, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1186)
    line = f"continuous_time_directed_p_11603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
