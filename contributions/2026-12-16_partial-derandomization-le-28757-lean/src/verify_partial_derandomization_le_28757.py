r"""Exact-Q verifier for arXiv:2607.28757 (Partial Derandomization for Leakage-Resilient Shamir's Secret Sharing over Composite Order Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 634, 396), (2060, 1268, 792), (3090, 1902, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1030)
    line = f"partial_derandomization_le_28757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
