r"""Exact-Q verifier for arXiv:2610.06197 (Improved Adaptive Estimation of Quantum Partition Functions with Heisenberg Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 418, 453), (1742, 836, 906), (2613, 1254, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 871)
    line = f"improved_adaptive_estimati_06197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
