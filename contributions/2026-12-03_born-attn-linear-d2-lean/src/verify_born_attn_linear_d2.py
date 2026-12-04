"""Exact-Q verifier for arXiv:2612.02459 (Born Attention O(T*d^2) vs Softmax O(T^2*d) crossover)."""
import hashlib

def main():
    T, d = 4096, 64
    born_ops = T * d * d
    soft_ops = T * T * d
    assert d < T and born_ops < soft_ops
    assert soft_ops - born_ops == T * d * (T - d)
    line = f"T={T} d={d} born_ops={born_ops} soft_ops={soft_ops}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
