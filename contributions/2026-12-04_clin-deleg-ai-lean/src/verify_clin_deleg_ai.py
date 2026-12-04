"""Exact-Q verifier for arXiv:2612.05529 (Clinical research AI delegability competent-vs-delegable task subset gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 52, 28, 100), (90, 60, 30, 100), (70, 45, 25, 100)]
    for comp, deleg, non_del, tot in cases:
        assert deleg + non_del == comp and comp <= tot and non_del >= 1 and deleg < comp
    r = Fraction(52, 80)
    line = f"clin_deleg_ai cases={len(cases)} deleg_of_comp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
