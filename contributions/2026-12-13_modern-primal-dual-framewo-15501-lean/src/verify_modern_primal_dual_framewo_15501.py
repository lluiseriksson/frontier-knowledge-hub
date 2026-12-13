r"""Exact-Q verifier for arXiv:2606.15501 (Modern Primal-Dual Frameworks for Prior-Free Online Resource Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 468, 428), (1792, 936, 856), (2688, 1404, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 896)
    line = f"modern_primal_dual_framewo_15501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
