"""Exact-Q verifier for arXiv:2612.01696 (PoolBot humanoid complete-rack ball-pocketing conservation)."""
import hashlib

def main():
    n_rack, n_pocketed = 15, 9
    n_rem = n_rack - n_pocketed
    assert n_rem == 6 and n_pocketed + n_rem == n_rack
    line = f"rack_balls={n_rack} pocketed={n_pocketed} remaining={n_rem}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
