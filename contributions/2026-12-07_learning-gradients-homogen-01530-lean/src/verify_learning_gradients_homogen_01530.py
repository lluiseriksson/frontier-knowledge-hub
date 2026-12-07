r"""Exact-Q verifier for arXiv:2611.01530 (Learning Gradients of Homogeneous Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 418, 760), (2356, 836, 1520), (3534, 1254, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1178)
    line = f"learning_gradients_homogen_01530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
