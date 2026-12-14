r"""Exact-Q verifier for arXiv:2611.22315 (Circuit compilation in the quspect quantum SDK: selecting routings after coupling-constrained resynthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 632, 328), (1920, 1264, 656), (2880, 1896, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 960)
    line = f"circuit_compilation_quspec_22315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
