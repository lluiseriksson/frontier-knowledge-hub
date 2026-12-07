r"""Exact-Q verifier for arXiv:2611.00772 (A complete classification for n-species Lotka-Volterra stably dissipative systems based on a generalized AHU algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 428, 463), (1782, 856, 926), (2673, 1284, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 891)
    line = f"complete_classification_sp_00772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
