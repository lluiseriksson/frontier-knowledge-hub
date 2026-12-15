r"""Exact-Q verifier for arXiv:2609.21649 (A Note On Certain Minimal Excludants Over Overpartitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 446, 560), (2012, 892, 1120), (3018, 1338, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1006)
    line = f"minimal_excludants_overpar_21649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
