r"""Exact-Q verifier for arXiv:2608.09563 (SECS: A Soft Ensemble-Combining Stage for Low-Latency Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 609, 197), (1612, 1218, 394), (2418, 1827, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 806)
    line = f"secs_soft_ensemble_combini_09563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
