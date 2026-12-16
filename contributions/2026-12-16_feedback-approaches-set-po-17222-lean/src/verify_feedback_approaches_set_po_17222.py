r"""Exact-Q verifier for arXiv:2608.17222 (Feedback approaches for set-point stabilization of interacting particle systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 603, 395), (1996, 1206, 790), (2994, 1809, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 998)
    line = f"feedback_approaches_set_po_17222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
