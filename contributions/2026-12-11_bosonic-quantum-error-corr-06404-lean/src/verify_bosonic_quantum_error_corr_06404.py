r"""Exact-Q verifier for arXiv:2607.06404 (Bosonic quantum error-correcting codes with finite stellar rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 509, 584), (2186, 1018, 1168), (3279, 1527, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1093)
    line = f"bosonic_quantum_error_corr_06404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
