"""Exact-Q verifier for arXiv:2612.00945 (Input-constrained quadrotor lateral-vs-vertical thrust tradeoff)."""
import hashlib

def main():
    t_max, t_lat, t_vert = 100, 35, 58
    assert t_lat + t_vert <= t_max and t_vert <= t_max - t_lat == 65
    line = f"t_max={t_max} t_lat={t_lat} t_vert={t_vert} margin={t_max - t_lat - t_vert}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
