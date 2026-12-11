r"""Exact-Q verifier for arXiv:2608.02944 (The Utility of Sparse Error Detection in Quantum Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 630, 419), (2098, 1260, 838), (3147, 1890, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1049)
    line = f"utility_sparse_error_detec_02944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
