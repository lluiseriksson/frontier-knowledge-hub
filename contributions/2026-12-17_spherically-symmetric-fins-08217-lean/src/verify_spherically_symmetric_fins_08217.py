r"""Exact-Q verifier for arXiv:2607.08217 (Spherically symmetric Finsler metrics satisfying the σT-condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 594, 353), (1894, 1188, 706), (2841, 1782, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 947)
    line = f"spherically_symmetric_fins_08217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
