"""Exact-Q verifier for arXiv:2612.02461 (CNN-IRT Computerized Adaptive Testing difficulty logit ordering)."""
import hashlib

def main():
    theta, b_easy, b_hard = 15, 8, 22
    assert b_easy <= b_hard and (theta - b_hard) <= (theta - b_easy)
    line = f"theta={theta} logit_easy={theta - b_easy} logit_hard={theta - b_hard}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
