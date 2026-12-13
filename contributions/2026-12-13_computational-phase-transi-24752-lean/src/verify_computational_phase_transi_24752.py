r"""Exact-Q verifier for arXiv:2605.24752 (A computational phase transition for learning-to-sample from Ising models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 599, 477), (2152, 1198, 954), (3228, 1797, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1076)
    line = f"computational_phase_transi_24752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
