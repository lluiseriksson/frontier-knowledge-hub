"""Exact-Q verifier for arXiv:2612.00960 (HPC Navigator GPU cluster quota enforcement gate)."""
import hashlib

def admit(used: int, req: int, cap: int) -> int:
    return used + req if used + req <= cap else used

def main():
    cap = 16
    used = 10
    for req in [4, 8, 2, 5]:
        used = admit(used, req, cap)
        assert used <= cap
    assert used == 16
    line = f"cap={cap} final_used={used} zero_oversubscription=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
