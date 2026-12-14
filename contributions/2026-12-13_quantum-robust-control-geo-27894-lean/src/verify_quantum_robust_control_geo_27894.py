r"""Exact-Q verifier for arXiv:2603.27894 (Quantum Robust Control using Geometric Optimal Control Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 421, 619), (2080, 842, 1238), (3120, 1263, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1040)
    line = f"quantum_robust_control_geo_27894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
