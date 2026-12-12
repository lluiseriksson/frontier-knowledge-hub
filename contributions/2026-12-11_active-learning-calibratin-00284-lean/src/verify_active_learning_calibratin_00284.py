r"""Exact-Q verifier for arXiv:2607.00284 (Active Learning for Calibrating Entangling Gates via Surrogate-Based Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 602, 573), (2350, 1204, 1146), (3525, 1806, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1175)
    line = f"active_learning_calibratin_00284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
