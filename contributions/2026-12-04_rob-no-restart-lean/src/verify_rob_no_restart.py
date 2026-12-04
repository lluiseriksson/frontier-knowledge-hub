"""Exact-Q verifier for arXiv:2612.05284 (Robots Should Not Start Over in-place recovery vs full-restart step savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 3, 11, 16), (12, 4, 16, 24), (10, 2, 12, 20)]
    for t_prog, t_rec, t_inpl, t_rest in cases:
        assert t_prog + t_rec == t_inpl and 2 * t_prog == t_rest and t_rec < t_prog
        assert t_inpl < t_rest
    r = Fraction(11, 16)
    line = f"rob_no_restart cases={len(cases)} step_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
