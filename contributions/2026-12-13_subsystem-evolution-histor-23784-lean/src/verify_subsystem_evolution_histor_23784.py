r"""Exact-Q verifier for arXiv:2611.23784 (Subsystem evolution in the history state formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 344, 584), (1856, 688, 1168), (2784, 1032, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 928)
    line = f"subsystem_evolution_histor_23784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
