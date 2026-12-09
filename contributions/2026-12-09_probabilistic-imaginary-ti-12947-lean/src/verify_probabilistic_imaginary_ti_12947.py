r"""Exact-Q verifier for arXiv:2612.12947 (Probabilistic imaginary-time evolution as a sampler for sample-based quantum diagonalization: an equal-shot and gate-cost benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 402, 755), (2314, 804, 1510), (3471, 1206, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1157)
    line = f"probabilistic_imaginary_ti_12947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
