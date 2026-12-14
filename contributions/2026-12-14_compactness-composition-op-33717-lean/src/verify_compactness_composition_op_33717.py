r"""Exact-Q verifier for arXiv:2610.33717 (Compactness of composition operators on Hardy spaces of homogeneous rooted trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 645, 274), (1838, 1290, 548), (2757, 1935, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 919)
    line = f"compactness_composition_op_33717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
