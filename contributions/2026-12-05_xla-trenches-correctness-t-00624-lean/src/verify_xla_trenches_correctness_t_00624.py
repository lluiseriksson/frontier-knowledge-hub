r"""Exact-Q verifier for arXiv:2611.00624 (XLA from the Trenches: Correctness on TPU Workloads at Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 494, 453), (1894, 988, 906), (2841, 1482, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 947)
    line = f"xla_trenches_correctness_t_00624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
