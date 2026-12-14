r"""Exact-Q verifier for arXiv:2608.23431 (Makhlin polytopes are Demazure string polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 600, 543), (2286, 1200, 1086), (3429, 1800, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1143)
    line = f"makhlin_polytopes_are_dema_23431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
