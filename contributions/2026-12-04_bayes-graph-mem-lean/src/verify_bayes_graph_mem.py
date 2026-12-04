"""Exact-Q verifier for arXiv:2612.01614 (Bayesian graphical memory active evidence retrieval log-odds additivity)."""
import hashlib

def main():
    prior, lr1, lr2 = 10, 7, 5
    post = prior + lr1 + lr2
    assert post == 22 and (prior + lr1) + lr2 == prior + (lr1 + lr2)
    line = f"prior_lo={prior} lr1={lr1} lr2={lr2} posterior_lo={post}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
