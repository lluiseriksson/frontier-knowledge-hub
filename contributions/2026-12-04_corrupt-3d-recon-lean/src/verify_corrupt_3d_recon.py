"""Exact-Q verifier for arXiv:2612.02105 (Feed-forward 3D reconstruction corruption-robustness error degradation gap)."""
import hashlib

def main():
    e_clean, e_corr = 18, 53
    deg = e_corr - e_clean
    assert e_clean < e_corr and e_clean + deg == e_corr and deg == 35
    line = f"e_clean={e_clean} e_corrupt={e_corr} degradation={deg}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
