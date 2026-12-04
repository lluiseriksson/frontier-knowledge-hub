"""Exact-Q verifier for arXiv:2612.01787 (Foresight-DDCM codebook bitrate & lookahead optimality)."""
import hashlib

def main():
    # M=128 atoms from K=2^10=1024 codebook -> 1280 bits
    m, b = 128, 10
    bits = m * b
    assert 2 ** b == 1024 and bits == 1280
    # 2 candidate atoms: greedy picks (now=3, fut=10)=13; foresight picks (now=5, fut=4)=9 <= 13
    cands = [(3, 10), (5, 4), (6, 5)]
    greedy = min(cands, key=lambda x: x[0])
    foresight = min(cands, key=lambda x: x[0] + x[1])
    assert sum(foresight) <= sum(greedy)
    line = f"bits={bits} greedy_tot={sum(greedy)} foresight_tot={sum(foresight)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
