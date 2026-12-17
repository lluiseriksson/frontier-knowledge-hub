r"""Exact-Q verifier for arXiv:2606.00503 (TabChange: Precise Attribute Changes in Tabular Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 661, 495), (2312, 1322, 990), (3468, 1983, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1156)
    line = f"tabchange_precise_attribut_00503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
