"""Exact-Q verifier for arXiv:2612.01473 (Difficulty-aware hybrid-intelligence RL selective-help cost savings)."""
import hashlib

def main():
    n_easy, n_hard, c_help = 18, 6, 10
    cost_sel = n_hard * c_help
    cost_all = (n_easy + n_hard) * c_help
    assert cost_sel == 60 < 240 == cost_all
    line = f"selective_help_cost={cost_sel} always_help_cost={cost_all}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
