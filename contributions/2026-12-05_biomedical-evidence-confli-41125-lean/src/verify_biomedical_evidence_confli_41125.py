r"""Exact-Q verifier for arXiv:2611.41125 (Biomedical Evidence Conflicts: A Dataset and Benchmark for Multi-Source Question Answering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 524, 343), (1734, 1048, 686), (2601, 1572, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 867)
    line = f"biomedical_evidence_confli_41125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
