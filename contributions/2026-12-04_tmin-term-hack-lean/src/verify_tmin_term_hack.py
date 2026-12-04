"""Exact-Q verifier for arXiv:2612.04874 (TMin terminal-agent genuine-solve vs reward-hacked rollout decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(65, 15, 80, 100), (110, 30, 140, 200), (40, 10, 50, 80)]
    for gen_ok, hacked, rewarded, tot in cases:
        assert gen_ok + hacked == rewarded and rewarded <= tot and hacked >= 1
        assert gen_ok < rewarded
    r = Fraction(15, 80)
    line = f"tmin_term_hack cases={len(cases)} hack_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
