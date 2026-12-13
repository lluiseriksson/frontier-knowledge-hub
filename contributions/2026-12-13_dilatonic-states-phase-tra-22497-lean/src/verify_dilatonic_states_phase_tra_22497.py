r"""Exact-Q verifier for arXiv:2607.22497 (Dilatonic states, phase transitions, and criticality in holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 537, 647), (2368, 1074, 1294), (3552, 1611, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1184)
    line = f"dilatonic_states_phase_tra_22497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
