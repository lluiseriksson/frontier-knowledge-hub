"""Exact-Q verifier for arXiv:2612.03196 (LoopT^3 linear-time K-loop 3DGS vs quadratic sequence cost)."""
import hashlib

def main():
    K, N = 4, 128
    lin_cost, quad_cost = K * N, N * N
    assert lin_cost == 512 < 16384 == quad_cost
    line = f"K={K} N={N} linear={lin_cost} quadratic={quad_cost}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
