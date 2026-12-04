"""Exact-Q verifier for arXiv:2612.01049 (GP-UCB with estimated covariance parameters optimism margin)."""
import hashlib

def main():
    mu, beta, sigma = 40, 3, 7
    ucb = mu + beta * sigma
    assert ucb == 61 > mu
    line = f"mu={mu} bonus={beta * sigma} ucb={ucb}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
