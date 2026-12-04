"""Exact-Q verifier for arXiv:2612.04031 (Commodity futures contract-roll persistence bias)."""
import hashlib
from fractions import Fraction

def main():
    p_cur = Fraction(7250, 100)
    roll = Fraction(-135, 100)
    p_next = p_cur + roll
    f = p_cur  # persistence benchmark
    err_same = p_cur - f
    err_rolled = p_next - f
    assert err_same == 0 and err_rolled == roll
    line = f"p_cur={p_cur} roll={roll} err_same={err_same} err_rolled={err_rolled}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
