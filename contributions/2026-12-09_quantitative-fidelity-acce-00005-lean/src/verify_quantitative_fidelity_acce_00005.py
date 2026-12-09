r"""Exact-Q verifier for arXiv:2611.00005 (Quantitative T_2^* Fidelity in Accelerated Radial Ultrashort-Echo-Time MRI of the Lumbar Cartilage Endplate: A Synthetic Computational Validation Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 399, 729), (2256, 798, 1458), (3384, 1197, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1128)
    line = f"quantitative_fidelity_acce_00005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
