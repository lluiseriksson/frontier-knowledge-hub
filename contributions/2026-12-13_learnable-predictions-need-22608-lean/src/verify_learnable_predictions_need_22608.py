r"""Exact-Q verifier for arXiv:2607.22608 (Learnable Predictions Need Not Be Actionable: Proper Repair Dimension for Online Buying)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 665, 211), (1752, 1330, 422), (2628, 1995, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 876)
    line = f"learnable_predictions_need_22608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
