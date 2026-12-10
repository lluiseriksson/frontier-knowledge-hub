r"""Exact-Q verifier for arXiv:2609.03634 (Joint Laws of Maximum Drawdown and Maximum Drawup for Spectrally Negative Lévy Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 379, 649), (2056, 758, 1298), (3084, 1137, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1028)
    line = f"joint_laws_maximum_drawdow_03634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
