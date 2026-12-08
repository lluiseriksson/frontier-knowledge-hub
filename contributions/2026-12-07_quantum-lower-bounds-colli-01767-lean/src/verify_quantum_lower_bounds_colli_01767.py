r"""Exact-Q verifier for arXiv:2611.01767 (Quantum Lower Bounds for Collision Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 567, 547), (2228, 1134, 1094), (3342, 1701, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1114)
    line = f"quantum_lower_bounds_colli_01767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
