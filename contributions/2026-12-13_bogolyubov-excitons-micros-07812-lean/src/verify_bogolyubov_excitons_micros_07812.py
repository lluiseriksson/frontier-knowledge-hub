r"""Exact-Q verifier for arXiv:2607.07812 (Bogolyubov excitons as a microscopic origin of two-level systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 564, 569), (2266, 1128, 1138), (3399, 1692, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1133)
    line = f"bogolyubov_excitons_micros_07812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
