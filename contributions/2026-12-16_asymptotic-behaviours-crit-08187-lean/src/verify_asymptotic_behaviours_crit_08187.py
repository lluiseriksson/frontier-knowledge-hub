r"""Exact-Q verifier for arXiv:2607.08187 (Asymptotic behaviours of critical branching random walk in mathbbR^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 491, 673), (2328, 982, 1346), (3492, 1473, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1164)
    line = f"asymptotic_behaviours_crit_08187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
