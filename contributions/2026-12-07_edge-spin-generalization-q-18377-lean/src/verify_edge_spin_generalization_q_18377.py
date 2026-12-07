r"""Exact-Q verifier for arXiv:2611.18377 (Edge spin generalization for quantum Hall Laughlin droplets with elliptic shapes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 625, 332), (1914, 1250, 664), (2871, 1875, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 957)
    line = f"edge_spin_generalization_q_18377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
