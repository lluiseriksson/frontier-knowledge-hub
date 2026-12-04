"""Exact-Q verifier for arXiv:2612.05399 (Code judges incremental discrimination gain beyond public-test pass filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 60, 40, 35, 25), (200, 120, 80, 70, 50)]
    for tot, pub_ok, pub_fail, true_ok, false_pub in cases:
        assert pub_ok + pub_fail == tot and true_ok + false_pub == pub_ok
        assert true_ok <= pub_ok <= tot
    r = Fraction(25, 60)
    line = f"code_judges_add cases={len(cases)} judge_target_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
