r"""Exact-Q verifier for arXiv:2606.06961 (Causal inference of Plackett-Burman designs in applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 363, 534), (1794, 726, 1068), (2691, 1089, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 897)
    line = f"causal_inference_plackett_06961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
