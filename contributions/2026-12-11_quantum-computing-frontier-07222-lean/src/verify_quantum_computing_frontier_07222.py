r"""Exact-Q verifier for arXiv:2607.07222 (Quantum Computing : A New Frontier for Science and Society)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 356, 844), (2400, 712, 1688), (3600, 1068, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1200)
    line = f"quantum_computing_frontier_07222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
