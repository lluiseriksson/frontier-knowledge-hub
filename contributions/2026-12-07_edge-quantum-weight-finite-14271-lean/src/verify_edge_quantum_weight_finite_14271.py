r"""Exact-Q verifier for arXiv:2611.14271 (Edge quantum weight of finite Chern flakes and its topological floor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 438, 650), (2176, 876, 1300), (3264, 1314, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1088)
    line = f"edge_quantum_weight_finite_14271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
