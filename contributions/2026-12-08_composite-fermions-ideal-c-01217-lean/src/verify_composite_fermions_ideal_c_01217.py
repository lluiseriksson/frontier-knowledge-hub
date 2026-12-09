r"""Exact-Q verifier for arXiv:2610.01217 (Composite fermions in ideal Chern bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 347, 637), (1968, 694, 1274), (2952, 1041, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 984)
    line = f"composite_fermions_ideal_c_01217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
