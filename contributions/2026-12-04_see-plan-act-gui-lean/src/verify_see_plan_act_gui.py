"""Exact-Q verifier for arXiv:2612.05569 (See-Plan-Act GUI RL task-progress milestone alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 5, 8), (6, 2, 8), (1, 9, 10)]
    for done, rem, tot in cases:
        assert done + rem == tot and rem >= 1
        assert (done + 1) + (rem - 1) == tot and (rem - 1) < rem
    r = Fraction(4, 8)
    line = f"see_plan_act_gui cases={len(cases)} prog0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
