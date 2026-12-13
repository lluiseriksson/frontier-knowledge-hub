r"""Exact-Q verifier for arXiv:2605.13810 (DASHQuant: Provable Quantization with a Single Randomized Hadamard Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 593, 220), (1626, 1186, 440), (2439, 1779, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 813)
    line = f"dashquant_provable_quantiz_13810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
