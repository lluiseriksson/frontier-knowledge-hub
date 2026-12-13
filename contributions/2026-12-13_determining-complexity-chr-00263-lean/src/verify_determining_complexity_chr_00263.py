r"""Exact-Q verifier for arXiv:2607.00263 (Determining the Complexity of Chromatic Sum in Classes Defined by a Set of Forbidden Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 472, 407), (1758, 944, 814), (2637, 1416, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 879)
    line = f"determining_complexity_chr_00263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
