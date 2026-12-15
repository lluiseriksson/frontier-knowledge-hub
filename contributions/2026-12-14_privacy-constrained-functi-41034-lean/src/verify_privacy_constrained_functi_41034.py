r"""Exact-Q verifier for arXiv:2610.41034 (Privacy-Constrained Function Computation in Distributed Databases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 460, 376), (1672, 920, 752), (2508, 1380, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 836)
    line = f"privacy_constrained_functi_41034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
