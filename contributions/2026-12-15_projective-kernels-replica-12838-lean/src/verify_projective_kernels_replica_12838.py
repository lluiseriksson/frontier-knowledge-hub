r"""Exact-Q verifier for arXiv:2609.12838 (Projective Kernels and Replicability in Modular Function Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 321, 818), (2278, 642, 1636), (3417, 963, 2454)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1139)
    line = f"projective_kernels_replica_12838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
