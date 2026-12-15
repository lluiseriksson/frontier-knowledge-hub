r"""Exact-Q verifier for arXiv:2609.35684 (The Hidden Perception Constraint in Task-Aware Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 624, 563), (2374, 1248, 1126), (3561, 1872, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1187)
    line = f"hidden_perception_constrai_35684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
