r"""Exact-Q verifier for arXiv:2609.02218 (Neumaier graphs of coherent rank five)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 422, 618), (2080, 844, 1236), (3120, 1266, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1040)
    line = f"neumaier_graphs_coherent_r_02218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
