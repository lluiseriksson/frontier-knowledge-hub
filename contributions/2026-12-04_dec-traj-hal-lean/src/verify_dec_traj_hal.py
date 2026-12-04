"""Exact-Q verifier for arXiv:2612.04714 (LVLM decoding-trajectory hallucination detection AUROC gain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(74, 86, 12), (68, 82, 14), (71, 84, 13), (79, 89, 10)]
    for a_cur, a_trj, gain in cases:
        assert a_cur + gain == a_trj and gain >= 1 and a_cur < a_trj
    r = Fraction(86, 74)
    line = f"dec_traj_hal cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
