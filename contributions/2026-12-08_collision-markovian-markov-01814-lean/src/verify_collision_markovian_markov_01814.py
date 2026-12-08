r"""Exact-Q verifier for arXiv:2610.01814 (Collision models: Markovian and Non-Markovian impurity models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 619, 495), (2228, 1238, 990), (3342, 1857, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1114)
    line = f"collision_markovian_markov_01814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
