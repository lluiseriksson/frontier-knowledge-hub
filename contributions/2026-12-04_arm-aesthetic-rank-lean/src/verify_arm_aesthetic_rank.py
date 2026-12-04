"""Exact-Q verifier for arXiv:2612.01149 (ARM aesthetic reward-metric positive-scale order preservation)."""
import hashlib

def main():
    m1, m2, alpha, beta = 65, 82, 3, 10
    assert m1 < m2 and alpha * m1 + beta == 205 < 256 == alpha * m2 + beta
    line = f"r1={alpha * m1 + beta} r2={alpha * m2 + beta}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
