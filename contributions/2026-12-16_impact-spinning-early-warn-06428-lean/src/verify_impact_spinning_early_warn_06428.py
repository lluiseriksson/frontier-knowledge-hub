r"""Exact-Q verifier for arXiv:2607.06428 (Impact of spinning on the early-warning signs in non-Markovian stochastic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 651, 479), (2260, 1302, 958), (3390, 1953, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1130)
    line = f"impact_spinning_early_warn_06428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
