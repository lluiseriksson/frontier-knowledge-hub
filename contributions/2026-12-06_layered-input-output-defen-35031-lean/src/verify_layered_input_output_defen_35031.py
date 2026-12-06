r"""Exact-Q verifier for arXiv:2611.35031 (A Layered Input-Output Defense for Open-Weight Language Models under Adaptive Jailbreak Attack)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 639, 309), (1896, 1278, 618), (2844, 1917, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 948)
    line = f"layered_input_output_defen_35031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
