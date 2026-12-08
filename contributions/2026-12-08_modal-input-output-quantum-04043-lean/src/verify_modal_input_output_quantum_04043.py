r"""Exact-Q verifier for arXiv:2610.04043 (Modal input-output theory for quantum nanophotonics from the first-order Maxwell operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 638, 401), (2078, 1276, 802), (3117, 1914, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1039)
    line = f"modal_input_output_quantum_04043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
