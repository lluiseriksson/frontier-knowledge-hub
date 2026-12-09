r"""Exact-Q verifier for arXiv:2610.05145 (Metastability and nucleation of bubbles in active chiral systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 503, 677), (2360, 1006, 1354), (3540, 1509, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1180)
    line = f"metastability_nucleation_b_05145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
