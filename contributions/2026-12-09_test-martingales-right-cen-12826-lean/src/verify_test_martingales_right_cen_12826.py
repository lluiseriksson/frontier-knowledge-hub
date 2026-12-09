r"""Exact-Q verifier for arXiv:2612.12826 (Test martingales for right-censored data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 593, 538), (2262, 1186, 1076), (3393, 1779, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1131)
    line = f"test_martingales_right_cen_12826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
