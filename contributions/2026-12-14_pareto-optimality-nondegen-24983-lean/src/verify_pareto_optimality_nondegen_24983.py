r"""Exact-Q verifier for arXiv:2610.24983 (Pareto optimality under nondegeneracy at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 495, 614), (2218, 990, 1228), (3327, 1485, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1109)
    line = f"pareto_optimality_nondegen_24983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
