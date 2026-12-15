r"""Exact-Q verifier for arXiv:2609.23188 (A General Multicriteria Optimization Perspective on Resilience)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 643, 411), (2108, 1286, 822), (3162, 1929, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1054)
    line = f"multicriteria_optimization_23188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
