"""Exact-Q verifier for arXiv:2612.04349 (Question-aligned relative 4D trajectories for MLLMs)."""
import hashlib

def main():
    p_obs = [10, 14, 19]
    p_obj = [25, 31, 40]
    w0 = 1000
    rel = [b - a for a, b in zip(p_obs, p_obj)]
    rel_shifted = [(b + w0) - (a + w0) for a, b in zip(p_obs, p_obj)]
    assert rel == rel_shifted == [15, 17, 21]
    vel = [y - x for x, y in zip(rel, rel[1:])]
    assert vel == [2, 4]
    line = f"rel={rel} rel_vel={vel} world_shift_invariant=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
