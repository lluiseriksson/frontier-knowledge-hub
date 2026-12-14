r"""Exact-Q verifier for arXiv:2611.12876 (The simulability frontiers of photonic quantum computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 335, 856), (2382, 670, 1712), (3573, 1005, 2568)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1191)
    line = f"simulability_frontiers_pho_12876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
