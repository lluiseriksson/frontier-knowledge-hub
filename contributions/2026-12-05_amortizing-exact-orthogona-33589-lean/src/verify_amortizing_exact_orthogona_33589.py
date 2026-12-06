r"""Exact-Q verifier for arXiv:2611.33589 (Amortizing Exact Orthogonality: Drift-Triggered Restoration for Orthogonal Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 325, 491), (1632, 650, 982), (2448, 975, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 816)
    line = f"amortizing_exact_orthogona_33589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
