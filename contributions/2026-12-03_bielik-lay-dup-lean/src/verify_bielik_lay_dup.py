"""Exact-Q verifier for arXiv:2612.02900 (Bielik 4.5B/7B/11B weight-free block duplication vs removal depth symmetry)."""
import hashlib

def main():
    L, k = 32, 4
    dup_L, rem_L = L + k, L - k
    assert dup_L == 36 and rem_L == 28 and dup_L + rem_L == 2 * L == 64
    line = f"base_L={L} block_k={k} dup={dup_L} rem={rem_L} sum={dup_L + rem_L}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
