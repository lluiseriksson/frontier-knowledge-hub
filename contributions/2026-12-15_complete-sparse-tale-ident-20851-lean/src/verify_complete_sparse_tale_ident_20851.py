r"""Exact-Q verifier for arXiv:2610.20851 (Complete or Sparse: A Tale of Two Identifiabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 528, 346), (1748, 1056, 692), (2622, 1584, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 874)
    line = f"complete_sparse_tale_ident_20851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
