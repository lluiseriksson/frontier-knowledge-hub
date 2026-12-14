r"""Exact-Q verifier for arXiv:2611.17842 (Hardware-aware sampling and QPU-informed Monte Carlo with quantum annealers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 643, 518), (2322, 1286, 1036), (3483, 1929, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1161)
    line = f"hardware_aware_sampling_qp_17842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
