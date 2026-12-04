"""Exact-Q verifier for arXiv:2612.01277 (Imperfect process-reward bias-floor reversal criterion)."""
import hashlib

def main():
    r_good, r_bad, bias_bad = 80, 65, 22
    assert r_bad < r_good and r_good < r_bad + bias_bad
    line = f"true_good={r_good} true_bad={r_bad} biased_bad={r_bad + bias_bad}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
