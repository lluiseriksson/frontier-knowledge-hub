"""Exact-Q verifier for arXiv:2612.00762 (TweenGS 4D Gaussian in-between frame supervision count)."""
import hashlib

def main():
    n_cap, k_tween = 16, 3
    n_sup = n_cap + (n_cap - 1) * k_tween
    assert n_sup == 61 and n_cap < n_sup
    line = f"captured_frames={n_cap} tween_per_gap={k_tween} supervised_frames={n_sup}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
