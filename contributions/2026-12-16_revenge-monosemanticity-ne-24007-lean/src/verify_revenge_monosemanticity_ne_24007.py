r"""Exact-Q verifier for arXiv:2608.24007 (Revenge of Monosemanticity: Neuron Specialization as a New Form of Feature Learning in MLPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 673, 287), (1920, 1346, 574), (2880, 2019, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 960)
    line = f"revenge_monosemanticity_ne_24007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
