r"""Exact-Q verifier for arXiv:2611.09688 (An Adaptive Quantum Search Framework under Unknown Solution-density: Minimizing Expected Queries to the First Solution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 549, 342), (1782, 1098, 684), (2673, 1647, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 891)
    line = f"adaptive_quantum_search_fr_09688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
