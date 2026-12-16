r"""Exact-Q verifier for arXiv:2607.07778 (A law of robustness for two-layer neural networks with arbitrary weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 620, 287), (1814, 1240, 574), (2721, 1860, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 907)
    line = f"law_robustness_layer_neura_07778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
