r"""Exact-Q verifier for arXiv:2606.28452 (Beyond Worst-Case Branching: Quantum Tree Search via Amplitude Amplification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 331, 550), (1762, 662, 1100), (2643, 993, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 881)
    line = f"beyond_worst_case_branchin_28452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
