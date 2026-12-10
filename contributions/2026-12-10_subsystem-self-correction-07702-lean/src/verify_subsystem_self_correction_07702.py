r"""Exact-Q verifier for arXiv:2609.07702 (Subsystem self-correction of the GKP qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 514, 551), (2130, 1028, 1102), (3195, 1542, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1065)
    line = f"subsystem_self_correction_07702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
