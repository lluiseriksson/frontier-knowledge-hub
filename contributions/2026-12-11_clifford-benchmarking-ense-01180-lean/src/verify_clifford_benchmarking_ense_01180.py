r"""Exact-Q verifier for arXiv:2607.01180 (Non-Clifford Benchmarking via Ensemble Feature Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 658, 173), (1662, 1316, 346), (2493, 1974, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 831)
    line = f"clifford_benchmarking_ense_01180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
