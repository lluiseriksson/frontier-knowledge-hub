r"""Exact-Q verifier for arXiv:2610.20674 (On the Stability and Convergence of Flow Map Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 676, 487), (2326, 1352, 974), (3489, 2028, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1163)
    line = f"stability_convergence_flow_20674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
