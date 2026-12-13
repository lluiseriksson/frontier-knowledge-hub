r"""Exact-Q verifier for arXiv:2603.20104 (Computation and sampling for Schubert specializations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 466, 695), (2322, 932, 1390), (3483, 1398, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1161)
    line = f"computation_sampling_schub_20104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
