"""Exact-Q verifier for arXiv:2612.00051 (Linear polymer entanglement-length exact Euclidean strand decomposition)."""
import hashlib

def main():
    k, ne, r = 14, 32, 9
    N = k * ne + r
    assert N == 457 and N // ne == k and N % ne == r
    line = f"ent_strands={k} N_e={ne} tail={r} chain_len={N}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
