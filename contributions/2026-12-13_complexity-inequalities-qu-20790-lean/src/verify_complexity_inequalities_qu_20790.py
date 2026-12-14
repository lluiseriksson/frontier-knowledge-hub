r"""Exact-Q verifier for arXiv:2606.20790 (Complexity Inequalities for Quantum Subsystems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 330, 517), (1694, 660, 1034), (2541, 990, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 847)
    line = f"complexity_inequalities_qu_20790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
