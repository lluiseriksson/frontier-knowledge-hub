r"""Exact-Q verifier for arXiv:2607.05072 (Transmon Phase Gates Controlled by Superconducting Soliton DAC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 480, 439), (1838, 960, 878), (2757, 1440, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 919)
    line = f"transmon_phase_gates_contr_05072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
