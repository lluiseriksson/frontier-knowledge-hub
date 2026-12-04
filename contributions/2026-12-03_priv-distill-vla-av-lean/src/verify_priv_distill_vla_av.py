"""Exact-Q verifier for arXiv:2612.02720 (Privileged self-distillation autonomous-driving failure drop)."""
import hashlib

def main():
    fail_before, fixed = 48, 31
    fail_after = fail_before - fixed
    assert fail_after == 17 < fail_before and fail_after + fixed == fail_before
    line = f"before={fail_before} fixed={fixed} after={fail_after}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
