"""Exact-Q verifier for arXiv:2612.02746 (CHORD off-policy denoising-chain replay update multiplier)."""
import hashlib

def main():
    rollouts, reuse_k = 10, 8
    on_policy_updates = rollouts
    chord_updates = rollouts * reuse_k
    assert chord_updates == 80 and chord_updates - on_policy_updates == rollouts * (reuse_k - 1)
    line = f"rollouts={rollouts} on_pol={on_policy_updates} chord={chord_updates}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
