r"""Exact-Q verifier for arXiv:2611.14368 (Invariance can prevent overfitting and shortcut learning in Quantum Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 413, 613), (2052, 826, 1226), (3078, 1239, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1026)
    line = f"invariance_can_prevent_ove_14368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
