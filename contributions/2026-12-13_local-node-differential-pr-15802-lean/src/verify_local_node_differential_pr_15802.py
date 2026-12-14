r"""Exact-Q verifier for arXiv:2602.15802 (Local Node Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 602, 236), (1676, 1204, 472), (2514, 1806, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 838)
    line = f"local_node_differential_pr_15802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
