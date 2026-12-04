"""Exact-Q verifier for arXiv:2612.00787 (Difference-in-Means activation steering reference-point translation invariance)."""
import hashlib

def main():
    mu_pos, mu_neg, ref = 34, 19, 10
    assert (mu_pos - ref) - (mu_neg - ref) == mu_pos - mu_neg == 15
    line = f"raw_dim_vec={mu_pos - mu_neg} ref_centered_vec={(mu_pos - ref) - (mu_neg - ref)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
