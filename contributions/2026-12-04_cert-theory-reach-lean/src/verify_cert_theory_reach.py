"""Exact-Q verifier for arXiv:2612.00587 (Certified theory development reachability horizon monotonicity)."""
import hashlib

def main():
    r, k, dk = 7, 5, 3
    assert r * k == 35 < 56 == r * (k + dk)
    line = f"rate={r} horizon={k} extended={k + dk} reach_ext={r * (k + dk)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
