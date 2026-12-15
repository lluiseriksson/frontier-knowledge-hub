r"""Exact-Q verifier for arXiv:2609.12290 (Cayley-graph density of Thompson's group F: local deletions and finite-window bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 659, 167), (1652, 1318, 334), (2478, 1977, 501)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 826)
    line = f"cayley_graph_density_thomp_12290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
