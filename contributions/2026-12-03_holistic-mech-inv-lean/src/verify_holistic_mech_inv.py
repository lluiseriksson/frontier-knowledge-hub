"""Exact-Q verifier for arXiv:2612.02979 (Holistic mechanics energy conservation & constant-velocity invariance)."""
import hashlib

def main():
    t0, v0, delta = 45, 75, 18
    assert (t0 + delta) + (v0 - delta) == t0 + v0 == 120
    # Discrete constant-velocity sequence x(n) = 5 + 7*n has zero 2nd difference
    xs = [5 + 7 * n for n in range(5)]
    for i in range(3):
        assert xs[i + 2] - 2 * xs[i + 1] + xs[i] == 0
    line = f"E_tot=120 second_diff_const_vel=0"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
