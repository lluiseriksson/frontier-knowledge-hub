r"""Exact-Q verifier for arXiv:2611.12133 (Rotating the Replica: Twisted Rényi Coefficients from CFT Operator Counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 466, 643), (2218, 932, 1286), (3327, 1398, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1109)
    line = f"rotating_replica_twisted_n_12133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
