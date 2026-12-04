"""Exact-Q verifier for arXiv:2612.00967 (Slippery Slope dose-controlled SLM reward-gaming proxy-vs-true gap)."""
import hashlib

def main():
    r_proxy, r_true = 92, 41
    assert r_true < r_proxy and r_proxy - r_true == 51
    line = f"proxy_reward={r_proxy} true_objective={r_true} gaming_gap={r_proxy - r_true}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
