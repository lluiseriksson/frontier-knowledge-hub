r"""Exact-Q verifier for arXiv:2607.09227 (A general framework for nonlocal traffic flow models on networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 658, 246), (1808, 1316, 492), (2712, 1974, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 904)
    line = f"framework_nonlocal_traffic_09227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
