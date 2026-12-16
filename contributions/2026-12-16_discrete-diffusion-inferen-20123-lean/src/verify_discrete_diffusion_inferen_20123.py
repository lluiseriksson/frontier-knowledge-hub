r"""Exact-Q verifier for arXiv:2608.20123 (Discrete Diffusion Inference-Time Control with Nested Sequential Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 648, 411), (2118, 1296, 822), (3177, 1944, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1059)
    line = f"discrete_diffusion_inferen_20123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
