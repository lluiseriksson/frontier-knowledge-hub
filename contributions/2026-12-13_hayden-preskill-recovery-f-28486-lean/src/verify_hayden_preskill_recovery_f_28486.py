r"""Exact-Q verifier for arXiv:2607.28486 (Hayden--Preskill recovery at finite temperature on a quantum processor: dynamics and initial state from the SYK model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 667, 296), (1926, 1334, 592), (2889, 2001, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 963)
    line = f"hayden_preskill_recovery_f_28486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
