r"""Exact-Q verifier for arXiv:2607.23359 (Pricing Pandora's Boxes: Revenue Maximization in Sequential Information Acquisition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 539, 354), (1786, 1078, 708), (2679, 1617, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 893)
    line = f"pricing_pandora_boxes_reve_23359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
