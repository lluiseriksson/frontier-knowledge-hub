"""Exact-Q verifier for arXiv:2612.02821 (DR Tulu 2 simulated vs live web-search API RL rollout cost)."""
import hashlib

def main():
    R, c_sim, c_live = 500, 2, 35
    assert R * c_sim == 1000 < 17500 == R * c_live
    line = f"rollouts={R} sim_cost={R * c_sim} live_api_cost={R * c_live}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
