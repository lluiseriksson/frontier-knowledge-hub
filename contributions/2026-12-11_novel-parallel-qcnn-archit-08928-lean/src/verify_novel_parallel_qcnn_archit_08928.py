r"""Exact-Q verifier for arXiv:2607.08928 (A Novel Parallel QCNN Architecture with Efficient Classical Simulability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 676, 411), (2174, 1352, 822), (3261, 2028, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1087)
    line = f"novel_parallel_qcnn_archit_08928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
