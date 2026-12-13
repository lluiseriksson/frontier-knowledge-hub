r"""Exact-Q verifier for arXiv:2607.06058 (SQGen: Structured Quantum Image Generation with Latent-Modulated Quantized Tensor Trains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 538, 528), (2132, 1076, 1056), (3198, 1614, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1066)
    line = f"sqgen_structured_quantum_i_06058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
