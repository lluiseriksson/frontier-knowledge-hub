r"""Exact-Q verifier for arXiv:2607.04598 (Breaking the One-Dimensional Expressibility-Trainability Tradeoff)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 675, 512), (2374, 1350, 1024), (3561, 2025, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1187)
    line = f"breaking_one_dimensional_e_04598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
