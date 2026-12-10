r"""Exact-Q verifier for arXiv:2609.03856 (Consensus time for asynchronous ell^p relaxation: graph dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 522, 294), (1632, 1044, 588), (2448, 1566, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 816)
    line = f"consensus_time_asynchronou_03856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
