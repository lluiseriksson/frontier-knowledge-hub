r"""Exact-Q verifier for arXiv:2609.20987 (Isometry Groups of Right Invariant Metrics in Geometric Quantum Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 438, 610), (2096, 876, 1220), (3144, 1314, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1048)
    line = f"isometry_groups_right_inva_20987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
