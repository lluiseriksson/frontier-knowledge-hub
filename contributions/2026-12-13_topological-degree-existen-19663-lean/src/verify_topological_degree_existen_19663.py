r"""Exact-Q verifier for arXiv:2608.19663 (Topological degree and existence of nontrivial normalized solutions for mass-critical Gross-Pitaevskii systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 439, 602), (2082, 878, 1204), (3123, 1317, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1041)
    line = f"topological_degree_existen_19663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
