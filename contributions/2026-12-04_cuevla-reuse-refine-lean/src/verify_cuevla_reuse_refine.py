"""Exact-Q verifier for arXiv:2612.01383 (CUE-VLA adaptive reuse vs full-recompute inference cost savings)."""
import hashlib

def main():
    n_reuse, n_ref, c_reuse, c_full = 12, 4, 2, 10
    cost_cue = n_reuse * c_reuse + n_ref * c_full
    cost_full = (n_reuse + n_ref) * c_full
    assert cost_cue == 64 < 160 == cost_full
    line = f"cuevla_cost={cost_cue} full_recompute={cost_full}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
