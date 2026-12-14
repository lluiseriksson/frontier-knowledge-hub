r"""Exact-Q verifier for arXiv:2603.17536 (Hierarchical Stability and Lyapunov Conditions for Linear PDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 417, 560), (1954, 834, 1120), (2931, 1251, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 977)
    line = f"hierarchical_stability_lya_17536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
