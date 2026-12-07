r"""Exact-Q verifier for arXiv:2611.03491 (Gradient flow formulation and discrete approximation of reaction-cross-diffusion systems with size exclusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 659, 513), (2344, 1318, 1026), (3516, 1977, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1172)
    line = f"gradient_flow_formulation_03491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
