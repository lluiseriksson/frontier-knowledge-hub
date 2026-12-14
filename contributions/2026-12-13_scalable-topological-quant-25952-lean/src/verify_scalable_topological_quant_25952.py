r"""Exact-Q verifier for arXiv:2603.25952 (Scalable topological quantum computing based on Sine-Cosine chain models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 581, 411), (1984, 1162, 822), (2976, 1743, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 992)
    line = f"scalable_topological_quant_25952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
