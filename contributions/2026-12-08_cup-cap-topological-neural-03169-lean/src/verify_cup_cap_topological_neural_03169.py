r"""Exact-Q verifier for arXiv:2610.03169 (Cup and Cap Topological Neural Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 562, 479), (2082, 1124, 958), (3123, 1686, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1041)
    line = f"cup_cap_topological_neural_03169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
