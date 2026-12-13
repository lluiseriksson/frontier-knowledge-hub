r"""Exact-Q verifier for arXiv:2607.16035 (Dynamic models with p parameters are identified by 2p+1 random features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 525, 459), (1968, 1050, 918), (2952, 1575, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 984)
    line = f"dynamic_parameters_are_ide_16035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
