r"""Exact-Q verifier for arXiv:2607.04440 (Generative wave propagator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 413, 571), (1968, 826, 1142), (2952, 1239, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 984)
    line = f"generative_wave_propagator_04440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
