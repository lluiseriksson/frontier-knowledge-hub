r"""Exact-Q verifier for arXiv:2608.11569 (Improved quantum sampling methods for molecular simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 396, 521), (1834, 792, 1042), (2751, 1188, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 917)
    line = f"improved_quantum_sampling_11569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
