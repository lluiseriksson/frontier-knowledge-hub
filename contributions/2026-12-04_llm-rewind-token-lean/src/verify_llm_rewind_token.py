"""Exact-Q verifier for arXiv:2612.00779 (LLM inference-server quality checking & prefix-rewind token savings)."""
import hashlib

def main():
    n_prefix, n_bad, n_regen = 120, 15, 18
    cost_rewind = n_prefix + n_bad + n_regen
    cost_restart = (n_prefix + n_bad) + (n_prefix + n_regen)
    assert cost_rewind == 153 < 273 == cost_restart
    line = f"rewind_tokens={cost_rewind} full_restart_tokens={cost_restart}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
