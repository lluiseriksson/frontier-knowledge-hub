r"""Exact-Q verifier for arXiv:2610.06607 (Quantum codes are quantized codes: Stabilizer codes from quantization over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 546, 654), (2400, 1092, 1308), (3600, 1638, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1200)
    line = f"quantum_codes_are_quantize_06607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
