"""Exact-Q verifier for arXiv:2612.03025 (Pale Blue Dot compute-constrained remote-sensing pretraining budget)."""
import hashlib

def main():
    steps, tok_per_step, budget = 500, 1024, 600000
    used = steps * tok_per_step
    assert used == 512000 <= budget and budget - used == 88000
    line = f"steps={steps} used={used} budget={budget} headroom={budget - used}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
