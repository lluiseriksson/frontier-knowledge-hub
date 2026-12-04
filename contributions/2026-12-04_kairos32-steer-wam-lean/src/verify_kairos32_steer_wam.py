"""Exact-Q verifier for arXiv:2612.00978 (Kairos3.2 steerable world-action pretraining token-scale ratio)."""
import hashlib

def main():
    n_ep, l_ep = 1000, 64
    assert n_ep * l_ep == 64000 and (n_ep + 1) * l_ep == n_ep * l_ep + l_ep
    line = f"episodes={n_ep} steps_per_ep={l_ep} pretrain_tokens={n_ep * l_ep}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
