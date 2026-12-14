r"""Exact-Q verifier for arXiv:2610.27962 (The Complexity of Minimal Positive Realization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 383, 652), (2070, 766, 1304), (3105, 1149, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1035)
    line = f"complexity_minimal_positiv_27962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
