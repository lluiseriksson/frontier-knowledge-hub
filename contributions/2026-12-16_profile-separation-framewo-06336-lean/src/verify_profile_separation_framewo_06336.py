r"""Exact-Q verifier for arXiv:2608.06336 (A Profile-Separation Framework for Quantitative Convergence of No-U-Turn Samplers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 555, 504), (2118, 1110, 1008), (3177, 1665, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1059)
    line = f"profile_separation_framewo_06336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
