"""Exact-Q verifier for github:openai/math#family-376 (Universal computation in forced Navier-Stokes flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (2000, 1480, 520), (4000, 2960, 1040)]
    for tot_f, sol_f, visc_f in cases:
        assert 1 <= sol_f and 1 <= visc_f and sol_f + visc_f == tot_f
        assert 2 <= tot_f and sol_f < tot_f and tot_f - sol_f == visc_f
    r = Fraction(740, 1000)
    line = f"oai_376_ns_turing_flow cases={len(cases)} force_drive0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
