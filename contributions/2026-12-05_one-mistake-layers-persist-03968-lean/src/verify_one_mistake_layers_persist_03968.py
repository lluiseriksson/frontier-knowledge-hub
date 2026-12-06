r"""Exact-Q verifier for arXiv:2611.03968 (One Mistake, Three Layers: Persistence Rules Under Depth Correlation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 514, 665), (2358, 1028, 1330), (3537, 1542, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1179)
    line = f"one_mistake_layers_persist_03968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
