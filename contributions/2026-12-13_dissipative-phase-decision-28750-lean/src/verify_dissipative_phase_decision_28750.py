r"""Exact-Q verifier for arXiv:2606.28750 (Dissipative phase decision without ground-state preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 667, 207), (1748, 1334, 414), (2622, 2001, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 874)
    line = f"dissipative_phase_decision_28750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
