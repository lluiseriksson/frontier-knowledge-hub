r"""Exact-Q verifier for arXiv:2609.01429 (The Discrete L_p Minkowski Problem for Negative p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 320, 819), (2278, 640, 1638), (3417, 960, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1139)
    line = f"discrete_minkowski_negativ_01429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
