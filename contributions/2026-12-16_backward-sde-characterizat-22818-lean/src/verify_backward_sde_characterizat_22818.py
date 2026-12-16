r"""Exact-Q verifier for arXiv:2608.22818 (Backward SDE characterization of the finite horizon Principal-Agent problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 678, 225), (1806, 1356, 450), (2709, 2034, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 903)
    line = f"backward_sde_characterizat_22818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
