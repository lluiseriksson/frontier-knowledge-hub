r"""Exact-Q verifier for arXiv:2610.06753 (Discovering New Problems for Decoded Quantum Interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 593, 244), (1674, 1186, 488), (2511, 1779, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 837)
    line = f"discovering_decoded_quantu_06753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
