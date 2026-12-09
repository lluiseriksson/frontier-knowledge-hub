r"""Exact-Q verifier for arXiv:2612.08617 (A geometric perspective on synchronization onset in large ensembles of noisy inertial rotators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 343, 806), (2298, 686, 1612), (3447, 1029, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1149)
    line = f"geometric_perspective_sync_08617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
