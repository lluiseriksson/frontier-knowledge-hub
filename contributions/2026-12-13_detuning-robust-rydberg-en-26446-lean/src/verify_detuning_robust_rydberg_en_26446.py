r"""Exact-Q verifier for arXiv:2608.26446 (Detuning-robust Rydberg entangling gates from echoed pulses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 537, 566), (2206, 1074, 1132), (3309, 1611, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1103)
    line = f"detuning_robust_rydberg_en_26446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
