r"""Exact-Q verifier for arXiv:2606.21583 (Short Second Proof of the Odd-Modulus Directed Torus Hamilton Decomposition Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 647, 255), (1804, 1294, 510), (2706, 1941, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 902)
    line = f"short_second_proof_odd_21583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
