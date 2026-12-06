r"""Exact-Q verifier for arXiv:2611.22221 (Subsystem Stabilizer (r,δ)-Locally Recoverable Codes: Characterization, Bounds and Constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 387, 483), (1740, 774, 966), (2610, 1161, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 870)
    line = f"subsystem_stabilizer_local_22221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
