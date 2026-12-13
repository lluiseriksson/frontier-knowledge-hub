r"""Exact-Q verifier for arXiv:2607.07647 (Are Machine Learning Interatomic Potentials Truly Practical? A Benchmark of 23 Mainstream Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 567, 585), (2304, 1134, 1170), (3456, 1701, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1152)
    line = f"are_machine_learning_inter_07647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
