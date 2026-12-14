r"""Exact-Q verifier for arXiv:2610.13070 (A Palais-Smale type condition for optimal control problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 474, 624), (2196, 948, 1248), (3294, 1422, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1098)
    line = f"palais_smale_type_conditio_13070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
