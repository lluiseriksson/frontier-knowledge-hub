"""Exact-Q verifier for arXiv:2612.02941 (Dynamic test-time scaling candidate-evaluation savings)."""
import hashlib

def main():
    easy_steps, hard_steps, k_lo, k_hi = 75, 25, 1, 8
    uniform_evals = (easy_steps + hard_steps) * k_hi
    dyn_evals = easy_steps * k_lo + hard_steps * k_hi
    assert uniform_evals - dyn_evals == easy_steps * (k_hi - k_lo) == 525
    line = f"uniform={uniform_evals} dynamic={dyn_evals} saved={uniform_evals - dyn_evals}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
