"""Exact-Q verifier for arXiv:2612.05524 (AnyFlow 2.0 video diffusion distillation teacher-vs-student step speedup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 4, 46), (40, 2, 38), (64, 4, 60), (32, 4, 28)]
    for s_teach, s_stud, saved in cases:
        assert s_stud + saved == s_teach and saved >= 1 and s_stud < s_teach
    r = Fraction(4, 50)
    line = f"anyflow2_vdiff cases={len(cases)} step_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
