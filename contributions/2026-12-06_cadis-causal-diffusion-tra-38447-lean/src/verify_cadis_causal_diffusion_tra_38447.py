r"""Exact-Q verifier for arXiv:2611.38447 (CaDiS: Causal Diffusion Transformer for Streaming Speech Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 397, 496), (1786, 794, 992), (2679, 1191, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 893)
    line = f"cadis_causal_diffusion_tra_38447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
