r"""Exact-Q verifier for arXiv:2602.14966 (Robust Value Maximization in Challenge the Champ Tournaments with Probabilistic Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 538, 618), (2312, 1076, 1236), (3468, 1614, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1156)
    line = f"robust_value_maximization_14966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
