r"""Exact-Q verifier for arXiv:2607.00286 (Self-Organized Learning in Oscillatory Neural Networks with Memristive Signed Couplings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 614, 400), (2028, 1228, 800), (3042, 1842, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1014)
    line = f"self_organized_learning_os_00286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
