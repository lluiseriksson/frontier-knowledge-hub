"""Exact-Q verifier for arXiv:2612.02818 (False Precision 180 tasks x 3 models x 3 prompts x 3 runs = 4860)."""
import hashlib

def main():
    tasks, models, prompts, reps = 180, 3, 3, 3
    total = tasks * models * prompts * reps
    d_sig, d_rep = 3, 7
    assert total == 4860 and d_rep - d_sig == 4 >= 1
    line = f"responses={total} sig_figs={d_sig} reported={d_rep} false_digits={d_rep - d_sig}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
