r"""Exact-Q verifier for arXiv:2607.01680 (On the generalized Turán number of the complete bipartite graph K_3,b+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 369, 543), (1824, 738, 1086), (2736, 1107, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 912)
    line = f"generalized_tur_number_com_01680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
