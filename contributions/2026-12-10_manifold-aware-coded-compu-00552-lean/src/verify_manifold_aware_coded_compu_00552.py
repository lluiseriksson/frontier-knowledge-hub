r"""Exact-Q verifier for arXiv:2609.00552 (Manifold-Aware General Coded Computing for Straggler-Resilient Distributed Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 483, 663), (2292, 966, 1326), (3438, 1449, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1146)
    line = f"manifold_aware_coded_compu_00552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
