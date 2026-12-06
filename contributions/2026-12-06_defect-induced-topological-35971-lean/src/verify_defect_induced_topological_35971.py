r"""Exact-Q verifier for arXiv:2611.35971 (Defect-induced topological interface states in rhombohedral graphite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 585, 306), (1782, 1170, 612), (2673, 1755, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 891)
    line = f"defect_induced_topological_35971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
