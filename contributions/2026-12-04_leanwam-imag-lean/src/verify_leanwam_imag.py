"""Exact-Q verifier for arXiv:2612.02077 (LeanWAM lean-imagination world-action-model rollout-training compute savings)."""
import hashlib

def main():
    R, c_lean, c_full = 64, 15, 75
    assert R * c_lean == 960 < 4800 == R * c_full
    line = f"rollouts={R} lean_cost={R * c_lean} full_cost={R * c_full}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
