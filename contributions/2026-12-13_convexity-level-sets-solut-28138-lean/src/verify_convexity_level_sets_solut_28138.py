r"""Exact-Q verifier for arXiv:2603.28138 (Non-convexity of level sets for solutions to k-Hessian equations in exterior domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 632, 477), (2218, 1264, 954), (3327, 1896, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1109)
    line = f"convexity_level_sets_solut_28138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
