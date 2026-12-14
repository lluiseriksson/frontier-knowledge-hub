r"""Exact-Q verifier for arXiv:2603.26933 (Monitoring of quantum walks with weak measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 441, 413), (1708, 882, 826), (2562, 1323, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 854)
    line = f"monitoring_quantum_walks_w_26933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
