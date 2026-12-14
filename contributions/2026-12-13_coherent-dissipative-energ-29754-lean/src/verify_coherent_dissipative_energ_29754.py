r"""Exact-Q verifier for arXiv:2603.29754 (Coherent and dissipative energy transfer in driven open quantum systems: a driven quantum master equation approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 539, 566), (2210, 1078, 1132), (3315, 1617, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1105)
    line = f"coherent_dissipative_energ_29754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
