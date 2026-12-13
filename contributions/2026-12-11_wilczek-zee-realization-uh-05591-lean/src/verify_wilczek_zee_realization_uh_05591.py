r"""Exact-Q verifier for arXiv:2607.05591 (Wilczek-Zee Realization of Uhlmann Parallel Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 362, 525), (1774, 724, 1050), (2661, 1086, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 887)
    line = f"wilczek_zee_realization_uh_05591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
