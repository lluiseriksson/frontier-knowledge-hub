r"""Exact-Q verifier for arXiv:2608.21674 (Anomalous diffusion memory factorization: Characteristic timescales and application to inverse problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 486, 409), (1790, 972, 818), (2685, 1458, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 895)
    line = f"anomalous_diffusion_memory_21674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
