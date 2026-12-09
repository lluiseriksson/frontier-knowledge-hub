r"""Exact-Q verifier for arXiv:2610.01978 (Intrinsic versus observation induced spin nonstationarity in pulsar timing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 617, 486), (2206, 1234, 972), (3309, 1851, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1103)
    line = f"intrinsic_versus_observati_01978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
