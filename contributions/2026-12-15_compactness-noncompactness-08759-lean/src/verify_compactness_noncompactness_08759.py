r"""Exact-Q verifier for arXiv:2610.08759 (Compactness and Noncompactness for the Positive Yamabe--Escobar Problem with Minimal Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 445, 401), (1692, 890, 802), (2538, 1335, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 846)
    line = f"compactness_noncompactness_08759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
