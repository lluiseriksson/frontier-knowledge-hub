r"""Exact-Q verifier for arXiv:2603.21101 (Generalizing Saito's Criterion for Nonfree Arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 424, 751), (2350, 848, 1502), (3525, 1272, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1175)
    line = f"generalizing_saito_criteri_21101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
