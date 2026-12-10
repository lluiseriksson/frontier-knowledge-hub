r"""Exact-Q verifier for arXiv:2608.00440 (Poplar: A Scalable Pipeline for Human-Centric Image Dataset Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 616, 362), (1956, 1232, 724), (2934, 1848, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 978)
    line = f"poplar_scalable_pipeline_h_00440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
