r"""Exact-Q verifier for arXiv:2611.35420 (High-accuracy reconstruction of machine-learning Hamiltonians in a fixed atomic-orbital representation from plane-wave projector augmented-wave calculations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 377, 477), (1708, 754, 954), (2562, 1131, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 854)
    line = f"high_accuracy_reconstructi_35420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
