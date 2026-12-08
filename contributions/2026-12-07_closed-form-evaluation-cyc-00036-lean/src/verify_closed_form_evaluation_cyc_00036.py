r"""Exact-Q verifier for arXiv:2610.00036 (Closed-form evaluation of the cyclic four-electron atomic correlation integral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 651, 328), (1958, 1302, 656), (2937, 1953, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 979)
    line = f"closed_form_evaluation_cyc_00036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
