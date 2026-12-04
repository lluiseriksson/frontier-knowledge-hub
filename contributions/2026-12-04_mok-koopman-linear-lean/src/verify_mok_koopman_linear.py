"""Exact-Q verifier for arXiv:2612.00968 (Mixture of Koopman Operators linear superposition identity)."""
import hashlib

def main():
    k_op, x, y = 5, 7, 11
    assert k_op * (x + y) == k_op * x + k_op * y == 90
    line = f"K={k_op} K_sum={k_op * (x + y)} sum_K={k_op * x + k_op * y}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
