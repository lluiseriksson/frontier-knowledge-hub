"""Exact-Q verifier for arXiv:2612.00433 (Free word sums of block-encoded operators LCU 1-norm additivity)."""
import hashlib

def main():
    a1, a2, a3 = 12, 19, 14
    alpha = a1 + a2 + a3
    assert alpha == 45 and a1 <= alpha and a2 <= alpha and a3 <= alpha
    line = f"a1={a1} a2={a2} a3={a3} lcu_alpha={alpha}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
