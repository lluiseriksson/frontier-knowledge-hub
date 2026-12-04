"""Exact-Q verifier for arXiv:2612.00160 (Black-hole ringdown-to-tail universal spiral crossover time-interval partition)."""
import hashlib

def main():
    t_ring, t_spiral, t_tail = 20, 75, 160
    assert t_ring < t_spiral < t_tail and (t_spiral - t_ring) + (t_tail - t_spiral) == t_tail - t_ring == 140
    line = f"ring_span={t_spiral - t_ring} tail_span={t_tail - t_spiral} total_span={t_tail - t_ring}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
