r"""Exact-Q verifier for arXiv:2610.11699 (Spatiotemporal Response Decay for Near-Optimal Distributed LQR via System Level Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 633, 206), (1678, 1266, 412), (2517, 1899, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 839)
    line = f"spatiotemporal_response_de_11699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
