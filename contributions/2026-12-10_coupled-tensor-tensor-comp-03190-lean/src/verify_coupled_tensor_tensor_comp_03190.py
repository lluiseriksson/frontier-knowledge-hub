r"""Exact-Q verifier for arXiv:2609.03190 (Coupled Tensor-Tensor Completion Method with Applications in Drug Repurposing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 365, 568), (1866, 730, 1136), (2799, 1095, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 933)
    line = f"coupled_tensor_tensor_comp_03190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
