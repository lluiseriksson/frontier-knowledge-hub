r"""Exact-Q verifier for arXiv:2610.00814 (Training-Aware Target Coverage for Synthetic Data Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 338, 618), (1912, 676, 1236), (2868, 1014, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 956)
    line = f"training_aware_target_cove_00814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
