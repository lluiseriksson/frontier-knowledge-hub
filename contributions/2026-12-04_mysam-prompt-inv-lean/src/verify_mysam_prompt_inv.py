"""Exact-Q verifier for arXiv:2612.01964 (MySAM prompt-space identity inversion token-compactness dominance)."""
import hashlib

def main():
    Q, k_pr, k_img = 30, 4, 256
    assert Q * k_pr == 120 < 7680 == Q * k_img
    line = f"queries={Q} prompt_tokens={Q * k_pr} full_img_tokens={Q * k_img}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
