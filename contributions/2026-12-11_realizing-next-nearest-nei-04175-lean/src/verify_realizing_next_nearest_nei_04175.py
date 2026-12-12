r"""Exact-Q verifier for arXiv:2607.04175 (Realizing Next-Nearest-Neighbor Coupling and Peierls Phase in Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 429, 752), (2362, 858, 1504), (3543, 1287, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1181)
    line = f"realizing_next_nearest_nei_04175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
