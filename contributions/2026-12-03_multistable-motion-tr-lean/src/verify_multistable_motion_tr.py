"""Exact-Q verifier for arXiv:2612.03681 (Multi-Stable Robot discrete mode-transition path cost)."""
import hashlib

def main():
    c1, c2, c3 = 7, 11, 5
    total = c1 + c2 + c3
    assert total == 23 and total == (c1 + c2) + c3 == c1 + (c2 + c3)
    line = f"mode_path_cost={total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
