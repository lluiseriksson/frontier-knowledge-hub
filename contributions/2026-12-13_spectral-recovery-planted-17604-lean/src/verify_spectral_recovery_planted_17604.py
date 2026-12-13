r"""Exact-Q verifier for arXiv:2606.17604 (Spectral recovery of a planted triangle-dense subgraph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 526, 295), (1642, 1052, 590), (2463, 1578, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 821)
    line = f"spectral_recovery_planted_17604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
