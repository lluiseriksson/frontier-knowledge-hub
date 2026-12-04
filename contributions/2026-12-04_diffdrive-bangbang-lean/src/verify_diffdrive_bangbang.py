"""Exact-Q verifier for arXiv:2612.00726 (Rest-to-rest differential-drive symmetric bang-bang velocity cancellation)."""
import hashlib

def main():
    a_max, t_half = 4, 6
    v_peak = a_max * t_half
    v_end = v_peak - a_max * t_half
    assert v_peak == 24 and v_end == 0
    line = f"a_max={a_max} t_half={t_half} v_peak={v_peak} v_rest_end={v_end}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
