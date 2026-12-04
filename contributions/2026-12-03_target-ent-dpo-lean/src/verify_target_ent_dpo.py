"""Exact-Q verifier for arXiv:2612.03195 (Target-Entropy DPO quadratic entropy-deviation penalty)."""
import hashlib

def main():
    H_star = 120
    vals = [(H, (H - H_star) ** 2) for H in (80, 120, 155)]
    assert all(p >= 0 for _, p in vals) and vals[1][1] == 0 and vals[0][1] == 1600 and vals[2][1] == 1225
    line = f"H_star={H_star} penalties={vals}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
