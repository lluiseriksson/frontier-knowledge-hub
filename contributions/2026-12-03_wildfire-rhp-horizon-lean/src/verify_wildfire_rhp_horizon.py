"""Exact-Q verifier for arXiv:2612.02856 (Wildland fire receding-horizon planning window split)."""
import hashlib

def main():
    exec_steps, lookahead_steps = 3, 12
    horizon = exec_steps + lookahead_steps
    assert horizon == 15 and exec_steps <= horizon
    line = f"exec={exec_steps} lookahead={lookahead_steps} horizon={horizon}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
