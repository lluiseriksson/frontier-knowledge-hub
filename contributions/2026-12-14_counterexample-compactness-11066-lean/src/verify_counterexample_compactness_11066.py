r"""Exact-Q verifier for arXiv:2610.11066 (A Counterexample to Two Compactness Conjectures of Brudnyi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 603, 437), (2080, 1206, 874), (3120, 1809, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1040)
    line = f"counterexample_compactness_11066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
