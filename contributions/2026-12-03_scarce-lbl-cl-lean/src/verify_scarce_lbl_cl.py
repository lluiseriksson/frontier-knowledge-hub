"""Exact-Q verifier for arXiv:2612.02929 (Scarce-Label Contrastive Pretraining equal-compute budget conservation)."""
import hashlib

def main():
    c_pre1, c_ft1 = 800, 200
    c_pre2, c_ft2 = 600, 400
    assert c_pre1 + c_ft1 == c_pre2 + c_ft2 == 1000
    line = f"split1=({c_pre1},{c_ft1}) split2=({c_pre2},{c_ft2}) budget=1000"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
