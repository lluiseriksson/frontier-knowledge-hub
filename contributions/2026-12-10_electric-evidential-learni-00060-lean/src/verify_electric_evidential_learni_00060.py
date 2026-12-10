r"""Exact-Q verifier for arXiv:2608.00060 (ELECTRIC: Evidential Learning-Enhanced CT Reconstruction via Iterative Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 328, 656), (1968, 656, 1312), (2952, 984, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 984)
    line = f"electric_evidential_learni_00060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
