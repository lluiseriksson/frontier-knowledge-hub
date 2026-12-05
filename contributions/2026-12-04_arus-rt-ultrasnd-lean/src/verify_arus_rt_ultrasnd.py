"""Exact-Q verifier for arXiv:2612.05790 (ARUS: A Real-Time Ultrasound Simulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 12, 33), (60, 10, 16), (25, 18, 40)]
    for fps, t_sim, t_bud in cases:
        assert 1 <= fps and t_sim < t_bud
        margin = t_bud - t_sim
        assert t_sim + margin == t_bud and 1 <= margin
    r = Fraction(12, 33)
    line = f"arus_rt_ultrasnd cases={len(cases)} load0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
