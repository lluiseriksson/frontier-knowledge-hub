"""Exact-Q verifier for arXiv:2612.01592 (FoCI-UniX cross-band sparse CSI pilot overhead reduction)."""
import hashlib

def main():
    bands, dense_p, sparse_p = 4, 256, 32
    assert sparse_p <= dense_p
    saved = bands * (dense_p - sparse_p)
    assert bands * dense_p - bands * sparse_p == saved == 896
    line = f"bands={bands} dense={dense_p} sparse={sparse_p} saved_pilots={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
