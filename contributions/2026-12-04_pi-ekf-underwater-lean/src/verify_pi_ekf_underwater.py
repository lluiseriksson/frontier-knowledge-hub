"""Exact-Q verifier for arXiv:2612.01340 (Underwater physics-informed EKF 2x2 covariance Cauchy-Schwarz PSD check)."""
import hashlib

def main():
    p11, p22, p12 = 9, 16, 10
    det = p11 * p22 - p12 * p12
    assert det == 44 > 0 and p12 * p12 <= p11 * p22
    line = f"p11={p11} p22={p22} p12={p12} det={det}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
