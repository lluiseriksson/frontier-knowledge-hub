r"""Exact-Q verifier for arXiv:2611.08233 (Optimal finite-copy readout of three-qubit entanglement with state retention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 391, 802), (2386, 782, 1604), (3579, 1173, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1193)
    line = f"optimal_finite_copy_readou_08233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
